#!/usr/bin/env python3
# 莆仙戏去广告合并：检测右侧竖排黄色剧名字幕（戏曲有、广告/垫片无），
# 切掉广告段，把各录制段的戏曲部分合成一部完整戏曲。
# 开场保护（2026-12-19《太子含冤记》教训）：片头/剧名/演职表/「第一场」字卡
# 都没有右侧竖排黄字，整段开场会被当成一段长广告切掉（实测0-113秒全切，
# 成品从空台唱腔开始、没第一场）。开场是红幕画面（红幕占比0.66-0.74，
# 第一场字卡幕拉开时0.53渐降，广告实测0.000），故头段坏段里若有红幕段
# 一直接到戏曲开始，只切红幕之前的真广告，保留完整开场。见 _opening_keep_start。
# 用法: strip_ads.py --date 20261219 --outdir out seg1.ts seg2.ts ...
#       剧名自动识别（右侧竖排黄字OCR）；--title 可手动指定覆盖
# 输出: <outdir>/<日期>-opera.ts（超1.9GB自动分 <日期>-opera-1.ts / -2.ts ...）
#       资产名必须纯ASCII：GitHub Release会把中文文件名改成 <日期>-.-1.ts，清单链接随之404。
#       剧名写进清单行首标签 <日期>-<剧名>-<卷号>，下载器按标签命名本地文件。
#       识别失败回落标签 <日期>-莆仙戏（待改名）
# 依赖: ffmpeg, numpy, rapidocr-onnxruntime（Actions 里 pip install）
import argparse, json, os, re, subprocess, sys, tempfile, time, urllib.parse
from collections import Counter, defaultdict

FPS = 25
YELLOW_TH = 0.0012     # 右侧竖排剧名黄字占比下限：条带32x90=2880px，0.0012约3.5px；实测4字《兴宋风云》条带内3字中位0.0066、单字约5-9px(0.0017-0.0031)，2字剧名若靠下排只有1字进条带(y.15-.65)也须认出，故压到单稀疏字(4px=0.0014)以下；广告采样中位0.0007、p25=0，靠MIN_AD/MERGE_GAP/YELLOW_MAX防误判
YELLOW_MAX = 0.04      # 上限：戏曲竖排剧名实测0.011-0.018；广告黄绿景0.083(2026-12-18《牧郎情怨》片头广告误判戏曲留5秒)；特写短时超限由MIN_AD/MERGE_GAP保护不误切
AD_HEAD_MARGIN = 5     # 广告段头提前5秒切（转场帧黄字指标滞后，宁丢几秒戏曲不留广告头）
MIN_AD = 15            # 广告段最短秒数（场次字卡/黑场过渡约11秒，不切）
MERGE_GAP = 10         # 两段低黄字之间间隔<=10秒视为同一广告段（广告内黄字闪烁）
MAX_PART = 1900 * 1024 * 1024  # GitHub Release 单文件2GB上限留余量
RED_TH = 0.20          # 红幕占比下限（实测2026-12-19：广告0.000，剧场片头0.39-0.70，
                       # 剧名/演职/演员表0.66-0.74，第一场字卡0.53→0.01，舞台0.01）
RED_CREDITS_TH = 0.65  # 演职表红幕占比（实测0.66-0.74）；长红幕段须含演职表级红幕才认开场，
                       # 防整段红色广告被误留；短红幕段（<=MIN_AD，如只有第一场字卡）不要求

def log(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)

def analyze(path, strip_x0=0.84, strip_x1=0.94):
    """逐秒采样，返回 [(sec, yellow_ratio, is_slate, red_ratio)]。
    用帧号计时（TS时间戳会重置，不可信）。red_ratio 为全帧红幕占比（开场保护用）。"""
    import numpy as np
    cache = path + ".metrics.json"
    if os.path.exists(cache):
        rows = json.load(open(cache))
        if rows and len(rows[0]) >= 6:
            return [(r[0], r[1], r[3], r[5]) for r in rows]
        log("采样缓存无红幕指标，忽略缓存重新采样:", cache)
    W, H = 320, 180
    cmd = ["ffmpeg", "-v", "error", "-i", path, "-map", "0:v:0",
           "-vf", "select='not(mod(n\\,%d))',scale=%d:%d,format=rgb24" % (FPS, W, H),
           "-fps_mode", "passthrough", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE)
    fs = W * H * 3
    rows, i = [], 0
    while True:
        buf = p.stdout.read(fs)
        if len(buf) < fs:
            break
        a = np.frombuffer(buf, dtype=np.uint8).reshape(H, W, 3).astype(int)
        mean = a.reshape(-1, 3).mean(0)
        # 只认右侧竖排剧名位置(画面中段 y.15-.65)：纪录片右下角金框 y>0.65 会误判戏曲(2026-12-19尾巴教训)
        strip = a[int(H * .15):int(H * .65), int(W * strip_x0):int(W * strip_x1)]
        r, g, b = strip[:, :, 0], strip[:, :, 1], strip[:, :, 2]
        yellow = float(((r > 150) & (g > 120) & (b < 110)).mean())
        slate = bool(mean[2] > 150 and mean[1] > 110 and mean[0] < 80)  # 蓝色版权垫片
        fr, fg, fb = a[:, :, 0], a[:, :, 1], a[:, :, 2]
        red = float(((fr > 110) & (fg < 90) & (fb < 90) & (fr - fg > 60)).mean())
        rows.append((i, round(yellow, 4), slate, round(red, 4)))
        i += 1
    p.wait()
    return rows

def _opening_keep_start(rows, run_s, run_e, red_credits_th=RED_CREDITS_TH):
    """头段坏段 [run_s, run_e) 里若含开场（红幕片头/剧名/演职表/第一场字卡），
    返回开场起始秒（只切它之前的真广告）；没有则返回 None（整段按广告切）。

    判定：红幕秒（red>=RED_TH，间隔<=3秒桥接，如片头白闪1秒）连成的红幕段，
    须一直接到戏曲开始附近（段尾距 run_e <=20秒：第一场幕拉开后空台2-4秒，
    且开演特写黄字超YELLOW_MAX会被判坏段把run_e推后，2026-12-24《财丁贵》
    303-308秒特写推迟13秒，6秒门槛误拒开场保护），
    且长度>=5秒；长段（>MIN_AD）还须含演职表级红幕（red>=RED_CREDITS_TH
    持续>=10秒），防整段红色广告误留；短段（如录制正好从第一场字卡开始，
    红幕约8秒）不要求演职表。rows 无红幕指标（旧3元组）时返回 None，老行为。"""
    red = {}
    for row in rows:
        if len(row) >= 4 and run_s <= row[0] < run_e and row[3] >= RED_TH:
            red[row[0]] = row[3]
    if not red:
        return None
    stretches = []
    for sec in sorted(red):
        if stretches and sec - stretches[-1][1] <= 3:
            stretches[-1][1] = sec + 1
        else:
            stretches.append([sec, sec + 1])
    for s, e in stretches:
        if e - s < 5 or run_e - e > 20:
            continue
        if e - s > MIN_AD:
            credits = sum(1 for sec in range(s, e) if red.get(sec, 0) >= red_credits_th)
            if credits < 10:
                continue
        return s
    return None

def opera_ranges(rows, red_credits_th=RED_CREDITS_TH):
    """返回 (戏曲区间[(start_sec,end_sec)], 广告区间)。end为不含的秒。"""
    if not rows:
        return [], []
    total = rows[-1][0] + 1
    bad = [row[2] or row[1] <= YELLOW_TH or row[1] > YELLOW_MAX for row in rows]
    # 合并间隔<=MERGE_GAP的坏段
    runs = []
    for i, b in enumerate(bad):
        if b:
            if runs and i - runs[-1][1] <= MERGE_GAP:
                runs[-1][1] = i + 1
            else:
                runs.append([i, i + 1])
    ads = []
    opening_keep = None
    bad_before = 0
    for idx, (s, e) in enumerate(runs):
        # 头尾坏段无论多短都切（片头/片尾广告、垫片）；中间坏段>=MIN_AD才切（场次字卡不切）
        if e - s >= MIN_AD or idx == 0 and s <= 2 or idx == len(runs) - 1 and e >= total - 2:
            ad_s, ad_e = (max(0, s - AD_HEAD_MARGIN) if s > 2 else 0), e
            # 开场保护不能只认第一个坏段：2026-12-26仙游台43-51秒公益广告
            # 黄字误判戏曲，把含红幕开场的长坏段挤成第二个，剧名/演员表被切。
            # 开场前好秒<=30才认，防段中场次字卡误删前面戏曲。
            if opening_keep is None and s - bad_before <= 30 and s < 1200:
                keep = _opening_keep_start(rows, s, e, red_credits_th)
                if keep is not None:
                    opening_keep = keep
                    ad_e = keep
            if ad_e > ad_s:
                ads.append((ad_s, ad_e))
        bad_before += e - s
    opera, prev = [], 0
    for s, e in ads:
        if s > prev:
            opera.append((prev, s))
        prev = max(prev, e)
    if prev < total:
        opera.append((prev, total))
    if opening_keep is not None:
        # 开场之前的碎片（如广告黄字误判的几秒）不是戏曲，整段丢弃
        opera = [(max(s, opening_keep), e) for s, e in opera if e > opening_keep]
    # 去掉过短戏曲碎片（<5秒，多半是误检）
    opera = [(s, e) for s, e in opera if e - s >= 5]
    return opera, ads

def keyframe_offsets(path):
    """返回 [(视频包序号, 字节偏移)] 关键帧列表。"""
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0",
                        "-show_entries", "packet=pos,flags", "-of", "csv=p=0", path],
                       capture_output=True, text=True)
    out, idx = [], 0
    for line in r.stdout.splitlines():
        parts = line.strip().split(",")
        if len(parts) >= 2 and parts[0].isdigit():
            if "K" in parts[1]:
                out.append((idx, int(parts[0])))
            idx += 1
    return out

def cut_segment(path, ranges, out):
    """无损切分：按关键帧字节偏移切TS拼接。切点向戏曲内收（宁丢<=2秒戏曲不留广告）。"""
    import bisect
    keys = keyframe_offsets(path)
    kidx = [k[0] for k in keys]
    size = os.path.getsize(path)
    slices = []
    for s, e in ranges:
        start_frame, end_frame = s * FPS, e * FPS
        # 起点: >=start_frame 的第一个关键帧；终点: <=end_frame 的最后一个关键帧处截断
        i = bisect.bisect_left(kidx, start_frame)
        start_pos = keys[i][1] if i < len(keys) else size
        j = bisect.bisect_right(kidx, end_frame) - 1
        end_pos = keys[j][1] if j >= 0 else 0
        if s == 0:
            start_pos = 0
        if end_frame >= kidx[-1]:
            end_pos = size
        if end_pos <= start_pos:
            end_pos = size
        slices.append((start_pos, end_pos))
    log("切段", os.path.basename(path), "区间", ranges, "字节片", slices)
    # 每片单独重打时间戳再拼：原始TS的PTS基数巨大(8万+秒)且广告切点/段边界有跳变，
    # 裸字节拼接会让播放器时长错乱/播不了(2026-12-18《牧郎情怨》第2卷)。genpts从0重排。
    fixed = []
    with open(path, "rb") as fin:
        for i, (a, b) in enumerate(slices):
            raw = "%s.slice%d.raw.ts" % (out, i)
            fix = "%s.slice%d.fix.ts" % (out, i)
            fin.seek(a)
            remaining = b - a
            with open(raw, "wb") as fo:
                while remaining > 0:
                    chunk = fin.read(min(8 * 1024 * 1024, remaining))
                    if not chunk:
                        break
                    fo.write(chunk)
                    remaining -= len(chunk)
            subprocess.run(["ffmpeg", "-v", "error", "-fflags", "+genpts+igndts",
                            "-i", raw, "-c", "copy", "-avoid_negative_ts", "make_zero",
                            "-muxpreload", "0", "-muxdelay", "0", "-y", fix], check=True)
            os.remove(raw)
            fixed.append(fix)
    concat(fixed, out)
    for p in fixed:
        os.remove(p)

def concat(parts, out):
    if len(parts) == 1:
        subprocess.run(["ffmpeg", "-v", "error", "-fflags", "+genpts+igndts",
                        "-i", parts[0], "-c", "copy", "-avoid_negative_ts", "make_zero",
                        "-muxpreload", "0", "-muxdelay", "0", "-y", out], check=True)
        return
    lst = out + ".concat.txt"
    with open(lst, "w") as f:
        for p in parts:
            f.write("file '%s'\n" % os.path.abspath(p))
    subprocess.run(["ffmpeg", "-v", "error", "-f", "concat", "-safe", "0",
                    "-i", lst, "-c", "copy", "-muxpreload", "0", "-muxdelay", "0",
                    "-y", out], check=True)
    os.remove(lst)

def probe_duration(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v:0",
                        "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", path],
                       capture_output=True, text=True)
    try:
        return int(r.stdout.strip().splitlines()[-1]) / FPS
    except (ValueError, IndexError):
        return 0.0

def detect_title(segments, strip_x0=0.84, strip_x1=0.94):
    """自动识别剧名：抽高清帧裁右侧竖排黄字条带、旋转90°后OCR，多帧投票。
    实测样本（12-18午间段6，1920x1080）：旋转后识别《牧郎情怨》置信0.91-0.94。
    返回剧名或 None（识别失败）。"""
    try:
        from rapidocr_onnxruntime import RapidOCR
    except ImportError:
        log("[剧名] 未装 rapidocr-onnxruntime，跳过自动识别")
        return None
    eng = RapidOCR()
    votes, conf_sum = Counter(), defaultdict(float)
    with tempfile.TemporaryDirectory() as td:
        crop_x = max(0.0, strip_x0 - 0.02)
        crop_w = min(1.0 - crop_x, (strip_x1 - strip_x0) + 0.04)
        for si, seg in enumerate(segments[:3]):
            # 一遍解码抽4帧(25fps: 30/60/120/180秒处)，裁右侧条带旋转90°使竖排字变横排
            vf = ("select='eq(n\\,750)+eq(n\\,1500)+eq(n\\,3000)+eq(n\\,4500)"
                  "+eq(n\\,7500)+eq(n\\,15000)+eq(n\\,22500)+eq(n\\,30000)',"
                  "crop=iw*%.3f:ih*0.76:iw*%.3f:ih*0.12,transpose=1" % (crop_w, crop_x))
            subprocess.run(["ffmpeg", "-v", "error", "-i", seg, "-map", "0:v:0",
                            "-vf", vf, "-fps_mode", "passthrough",
                            "-y", os.path.join(td, "strip%d-%%d.png" % si)], capture_output=True)
            for png in sorted(__import__("glob").glob(os.path.join(td, "strip%d-*.png" % si))):
                frame_no = os.path.basename(png)
                try:
                    res, _ = eng(png)
                except Exception as e:
                    log("[剧名] OCR异常", e); continue
                for item in res or []:
                    text = re.sub(r"[^一-鿿]", "", item[1])
                    if (2 <= len(text) <= 8
                            and text not in ("莆仙戏", "莆田二套", "晚间剧场")
                            and not any(w in text for w in ("鼓浪", "厦门", "公益", "广告"))):
                        votes[text] += 1
                        conf_sum[text] += float(item[2])
                        log("[剧名] 候选", text, "置信%.2f" % float(item[2]),
                            os.path.basename(seg), "帧", frame_no)
            if votes:
                best, cnt = votes.most_common(1)[0]
                if cnt >= 3 and conf_sum[best] / cnt >= 0.85:
                    break
    if not votes:
        return None
    best = max(votes, key=lambda t: (votes[t], conf_sum[t]))
    if votes[best] < 2 and conf_sum[best] / votes[best] < 0.85:
        log("[剧名] 候选不可靠", best, "票数", votes[best],
            "置信%.2f" % (conf_sum[best] / votes[best]), "不采用")
        return None
    log("[剧名] 识别结果", best, "票数", votes[best])
    return best

def find_juzhong_end(path, total):
    """末段去小尾巴（2027-01-01用户定：要完整的、不要带别的小尾巴）：
    剧终后下一节目（如纪录片竖排人名+绿景）黄字指标会误判戏曲，靠OCR找「剧终」。
    扫末段最后1200秒、每3秒一帧裁底部中区OCR，返回保留终点秒（首个剧终+4秒，
    留谢幕淡出）；找不到返回None（回落原区间，靠尾帧复查兜底）。"""
    try:
        from rapidocr_onnxruntime import RapidOCR
    except ImportError:
        log("[去尾] 未装rapidocr，跳过剧终检测"); return None
    start = max(0, total - 1200)
    eng = RapidOCR(); hits = []
    with tempfile.TemporaryDirectory() as td:
        # 帧号计时：select每75帧(3秒)一帧，crop底部中区(剧终字幕在下方居中)
        vf = ("select='gte(n\\,%d)*not(mod(n\\,75))',"
              "crop=iw*0.6:ih*0.35:iw*0.2:ih*0.6,scale=960:-1" % (start * FPS))
        subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-map", "0:v:0",
                        "-vf", vf, "-vsync", "0", "-y",
                        os.path.join(td, "f-%04d.png")], capture_output=True)
        import glob as _glob
        for i, png in enumerate(sorted(_glob.glob(os.path.join(td, "f-*.png")))):
            try:
                res, _ = eng(png)
            except Exception:
                continue
            text = "".join(re.sub(r"[^一-鿿]", "", it[1]) for it in (res or []))
            if "剧终" in text:
                hits.append(start + i * 3)
    if not hits:
        log("[去尾] 末段最后1200秒未OCR到剧终，不截尾"); return None
    end = min(total, hits[0] + 4)
    log("[去尾] 剧终首现约%d秒，保留到%d秒，切掉其后%d秒小尾巴" % (hits[0], end, total - end))
    return end

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", required=True, help="如 20261219")
    ap.add_argument("--station", default="", help="台名，如莆田二套/仙游台，写进清单标签区分")
    ap.add_argument("--title", default="", help="剧名，如 牧郎情怨；不给则自动识别")
    ap.add_argument("--file-base", default="", help="成品文件名前缀(ASCII，如 20261218-mulangqingyuan)；不给用日期-剧名，中文名传Release会被改名")
    ap.add_argument("--outdir", default=".")
    ap.add_argument("--strip-x0", type=float, default=0.84, help="竖排剧名检测条带左界(画面宽占比)；仙游台剧名在最右边缘用0.90")
    ap.add_argument("--strip-x1", type=float, default=0.94, help="竖排剧名检测条带右界；仙游台用1.0")
    ap.add_argument("--red-credits-th", type=float, default=RED_CREDITS_TH,
                    help="演职表红幕占比下限；仙游台上下黑边稀释红幕(实测0.50-0.52)用0.45")
    ap.add_argument("--release-base", default="",
                    help="Release直链前缀，如 https://github.com/88168/daily-nodes/releases/download/opera"
                         "；给了清单行写直链，否则写文件名")
    ap.add_argument("segments", nargs="+", help="录制段 .ts 按顺序")
    args = ap.parse_args()
    os.makedirs(args.outdir, exist_ok=True)
    title = re.sub(r'[\\/:*?"<>|]', "", args.title).strip()
    title_ok = bool(title)
    if not title:
        title = detect_title(args.segments, args.strip_x0, args.strip_x1) or ""
        title_ok = bool(title)
    if not title:
        title = "莆仙戏"
        log("[剧名] 自动识别失败，回落", title, "清单标注待改名")
    base = args.file_base.strip() or "%s-opera" % args.date
    label_base = "%s-%s%s" % (args.date, (args.station.strip()+"-") if args.station.strip() else "", title)

    parts, total_src, total_ad = [], 0, 0
    for si, seg in enumerate(args.segments):
        rows = analyze(seg, args.strip_x0, args.strip_x1)
        opera, ads = opera_ranges(rows, args.red_credits_th)
        if si == len(args.segments) - 1 and rows:
            tail_end = find_juzhong_end(seg, rows[-1][0] + 1)
            if tail_end is not None:
                opera = [(a, min(b, tail_end)) for a, b in opera if a < tail_end]
                opera = [(a, b) for a, b in opera if b - a >= 3]
        total_src += rows[-1][0] + 1 if rows else 0
        total_ad += sum(e - s for s, e in ads)
        log(os.path.basename(seg), "总长%d秒 广告%d段%d秒 戏曲区间%s" %
            (rows[-1][0] + 1 if rows else 0, len(ads), sum(e - s for s, e in ads), opera))
        if not opera:
            log("  整段无戏曲，跳过")
            continue
        part = os.path.join(args.outdir, ".part-%s" % os.path.basename(seg))
        cut_segment(seg, opera, part)
        parts.append(part)

    if not parts:
        log("没有戏曲内容，退出")
        return 1
    # 按大小分卷：逐个 part 累加，超限就另起一卷（在段边界分，卷卷可独立播放）
    volumes, cur, cur_size = [], [], 0
    for p in parts:
        sz = os.path.getsize(p)
        if cur and cur_size + sz > MAX_PART:
            volumes.append(cur); cur, cur_size = [], 0
        cur.append(p); cur_size += sz
    if cur:
        volumes.append(cur)
    outs = []
    for i, vol in enumerate(volumes, 1):
        name = base + (".ts" if len(volumes) == 1 else "-%d.ts" % i)
        out = os.path.join(args.outdir, name)
        if len(vol) == 1:
            os.replace(vol[0], out)
        else:
            concat(vol, out)
            for p in vol:
                os.remove(p)
        outs.append(out)
        log("成品", out, "%.0fMB 时长%.0f秒" % (os.path.getsize(out) / 1e6, probe_duration(out)))
    log("原总长%d秒 去广告%d秒 成品%d个文件" % (total_src, total_ad, len(outs)))
    # 清单行：日期-剧名,直链（每卷一行；识别失败标注待改名）
    lines = []
    for i, o in enumerate(outs, 1):
        label = label_base if len(outs) == 1 else "%s-%d" % (label_base, i)
        if not title_ok:
            label += "（待改名）"
        name = os.path.basename(o)
        link = (args.release_base.rstrip("/") + "/" + urllib.parse.quote(name)
                if args.release_base else name)
        lines.append("%s,%s" % (label, link))
    with open(os.path.join(args.outdir, "清单.txt"), "a", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    # 结果json供workflow读（成品文件、剧名、是否识别成功、清单行）
    with open(os.path.join(args.outdir, "result.json"), "w", encoding="utf-8") as f:
        json.dump({"date": args.date, "title": title, "title_ok": title_ok,
                   "files": [os.path.basename(o) for o in outs],
                   "list_lines": lines}, f, ensure_ascii=False)
    log("清单行:\n" + "\n".join(lines))
    return 0

if __name__ == "__main__":
    sys.exit(main())

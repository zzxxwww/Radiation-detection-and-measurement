# -*- coding: utf-8 -*-
import openpyxl, os

paths = [
    (r"D:\learn\辐射探测与测量课程资料\实验课\2-4半导体探测器的认识\实验数据.xlsx", "08_半导体实验数据.txt"),
    (r"D:\learn\辐射探测与测量课程资料\实验课\2-2气体探测器的认识\实验数据—气体探测器的认识.xlsx", "09_气体实验数据_参考.txt"),
]
out_dir = r"D:\learn\辐射探测与测量课程资料\实验课\2-4半导体探测器的认识\_工作缓存"

for path, out_name in paths:
    wb = openpyxl.load_workbook(path, data_only=True)
    lines = [f"文件: {path}", f"工作表: {wb.sheetnames}"]
    for ws in wb.worksheets:
        lines.append(f"\n----- Sheet: {ws.title}  dims={ws.dimensions}  max_row={ws.max_row} max_col={ws.max_column} -----")
        for row in ws.iter_rows():
            vals = []
            for c in row:
                if c.value is not None:
                    vals.append(f"{c.coordinate}={c.value!r}")
            if vals:
                lines.append(" | ".join(vals))
        # 图表
        try:
            charts = getattr(ws, "_charts", [])
            if charts:
                lines.append(f"[图表数量: {len(charts)}]")
                for ch in charts:
                    t = None
                    try:
                        t = ch.title.tx.rich.p[0].r[0].t if ch.title else None
                    except Exception:
                        pass
                    lines.append(f"  chart type={type(ch).__name__} title={t}")
        except Exception:
            pass
    with open(os.path.join(out_dir, out_name), "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(out_name, "done")

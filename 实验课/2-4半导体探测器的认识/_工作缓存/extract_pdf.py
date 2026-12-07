# -*- coding: utf-8 -*-
import pymupdf, os, json

pdf_path = r"D:\learn\辐射探测与测量课程资料\实验课\2-4半导体探测器的认识\参考资料—半导体探测器的认知.pdf"
out_dir = r"D:\learn\辐射探测与测量课程资料\实验课\2-4半导体探测器的认识\_工作缓存"
img_dir = os.path.join(out_dir, "pdf_images")
os.makedirs(img_dir, exist_ok=True)

doc = pymupdf.open(pdf_path)
lines = []
info = {"page_count": doc.page_count, "pages": []}
for i, page in enumerate(doc):
    text = page.get_text("text")
    lines.append(f"\n\n========== PDF 第 {i+1} 页 ==========\n")
    lines.append(text)
    imgs = page.get_images(full=True)
    pinfo = {"page": i+1, "image_count": len(imgs), "images": []}
    for j, img in enumerate(imgs):
        xref = img[0]
        try:
            pix = pymupdf.Pixmap(doc, xref)
            if pix.n - pix.alpha >= 4:
                pix = pymupdf.Pixmap(pymupdf.csRGB, pix)
            fn = os.path.join(img_dir, f"p{i+1:02d}_img{j+1:02d}.png")
            pix.save(fn)
            pinfo["images"].append({"file": fn, "width": pix.width, "height": pix.height})
        except Exception as e:
            pinfo["images"].append({"xref": xref, "error": str(e)})
    info["pages"].append(pinfo)

with open(os.path.join(out_dir, "07_参考PDF_文本.txt"), "w", encoding="utf-8") as f:
    f.write("".join(lines))
with open(os.path.join(out_dir, "07_pdf_images_info.json"), "w", encoding="utf-8") as f:
    json.dump(info, f, ensure_ascii=False, indent=2)
print("pages:", doc.page_count)
print(json.dumps(info, ensure_ascii=False)[:2000])

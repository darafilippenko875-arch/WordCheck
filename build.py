SPECS="""
https://registry.npmjs.org/pdfjs-dist/-/pdfjs-dist-5.4.624.tgz 5c387457cd03cc2e7b9c9b1ed642e8148d1ba44c3b8e5b5b771526feb24b61b9 package/build/pdf.min.mjs pdf.mjs
https://registry.npmjs.org/pdfjs-dist/-/pdfjs-dist-5.4.624.tgz 5c387457cd03cc2e7b9c9b1ed642e8148d1ba44c3b8e5b5b771526feb24b61b9 package/build/pdf.worker.min.mjs pdf.worker.mjs
https://registry.npmjs.org/tesseract.js/-/tesseract.js-7.0.0.tgz 9a93bf51c3387f945d10a24bf8b3a4bf2e45c7c7161b8242aafbaf9d3c4b606a package/dist/tesseract.min.js tess.js
https://registry.npmjs.org/tesseract.js/-/tesseract.js-7.0.0.tgz 9a93bf51c3387f945d10a24bf8b3a4bf2e45c7c7161b8242aafbaf9d3c4b606a package/dist/worker.min.js worker.js
https://registry.npmjs.org/tesseract.js-core/-/tesseract.js-core-6.1.2.tgz 1b5863e7d912de9fc639222a38ede7876b2344565f8ad8d9527b242b0d793e24 package/tesseract-core-lstm.wasm.js core.js
https://registry.npmjs.org/@tesseract.js-data/eng/-/eng-1.0.0.tgz c9bddf2e2f0a214ac7918f3f4a3caf45e09ce8674fe26662ae7787ac8927f7bb package/4.0.0_best_int/eng.traineddata.gz eng.traineddata.gz
https://registry.npmjs.org/@tesseract.js-data/rus/-/rus-1.0.0.tgz 57b66bc5becf6ecfeb337c4eecf3d9770e17e3ea9f2c9c28e308c5cd04ce1be2 package/4.0.0_best_int/rus.traineddata.gz rus.traineddata.gz
https://registry.npmjs.org/exifr/-/exifr-7.1.3.tgz cf2515f5eed3a60ed33d5d4ad709af6acbe5d69a36e0d36924d80cb8b66a0dc2 package/dist/full.umd.js exifr.js"""
"""Prepare static Word Check dependencies without running third-party install scripts."""
from pathlib import Path
import hashlib, io, tarfile, subprocess, shutil
out=Path('public')
out.mkdir(exist_ok=True)
shutil.copyfile('index.html',out/'index.html')
cache={}
for line in SPECS.strip().splitlines():
    url,digest,member,name=line.split()
    if url not in cache:
        raw=subprocess.check_output(['curl','-fsSL','--retry','3','--max-time','90',url])
        if hashlib.sha256(raw).hexdigest()!=digest:raise ValueError(url)
        cache[url]=tarfile.open(fileobj=io.BytesIO(raw))
    archive=cache[url]
    (out/name).write_bytes(archive.extractfile(member).read())
    for item in archive:
        if item.name.lower() in ('package/license','package/license.md','package/license.txt'):
            (out/(name+'.LICENSE.txt')).write_bytes(archive.extractfile(item).read())
(out/'_headers').write_text('/*\n  Referrer-Policy: no-referrer\n  X-Content-Type-Options: nosniff\n')

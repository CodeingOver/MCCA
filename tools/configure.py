from pathlib import Path

import shutil

assets_dir = Path(__file__).parent.parent / "assets"


def configure_ocr_model():
    base_ocr = assets_dir / "resource" / "base" / "model" / "ocr"
    if base_ocr.exists():
        shutil.rmtree(base_ocr)
    shutil.copytree(
        assets_dir / "MaaCommonAssets" / "OCR" / "ppocr_v6" / "small",
        base_ocr,
    )
    legacy_tw_ocr = assets_dir / "resource" / "tw" / "model" / "ocr"
    if legacy_tw_ocr.exists():
        shutil.rmtree(legacy_tw_ocr)


if __name__ == "__main__":
    configure_ocr_model()

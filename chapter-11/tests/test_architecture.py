import ast
from pathlib import Path

def test_seam_general_code_names_no_language():
    """The general pipeline must not hardcode language codes."""
    root = Path(__file__).resolve().parents[1] / "babel"
    codes = {path.stem for path in (root / "languages").glob("*.py")
             if not path.stem.startswith("_")}
    assert codes, "No language modules found; check the example directory."
    tree = ast.parse((root / "pipeline.py").read_text(encoding="utf-8"))
    bad = sorted({node.value for node in ast.walk(tree)
                  if isinstance(node, ast.Constant)
                  and isinstance(node.value, str)
                  and node.value in codes})
    assert not bad, f"Language-specific logic in the general pipeline: {bad}"

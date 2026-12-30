import json, pathlib, subprocess, tempfile
app = pathlib.Path(__file__).resolve().parents[1] / "app"
with tempfile.TemporaryDirectory() as td:
    root = pathlib.Path(td)
    (root/"sub").mkdir()
    (root/"a").write_bytes(b"abc")
    (root/"sub"/"b").write_bytes(b"12345")
    (root/"link").symlink_to(root/"sub",target_is_directory=True)
    p=subprocess.run([str(app),"inventory",td],text=True,capture_output=True,check=True,timeout=10)
    r=json.loads(p.stdout)
    assert r == {"ok":True,"error":"","total":8,"files":[{"path":"a","size":3},{"path":"sub/b","size":5}]},r
    p=subprocess.run([str(app),"inventory",str(root/"a")],text=True,capture_output=True,check=True,timeout=10)
    assert not json.loads(p.stdout)["ok"]
print("host integration: real directory inventory and symlink exclusion passed")


# Offline build context from committed runtime source and exact private kit wheels.
# No package installs, Docker actions, remote access or local .env/database copy.
import argparse, hashlib, io, json, os, re, shutil, stat, subprocess, tempfile, zipfile
from pathlib import Path,PurePosixPath

PATHS=("manage.py","accounts","cart","contact","order","product","pizzashop","static","templates")
MANIFEST="eec9e908ecbcddbe3adc3736d467283cdba40fd50d2d429708b12988b23eddfa"
EXCLUDE={".git","venv","__pycache__","media","media_qa","qa_emails"}
def require(ok,msg):
    if not ok: raise SystemExit("FAIL: "+msg)
def sha(path):
    with path.open("rb") as f: return hashlib.file_digest(f,"sha256").hexdigest()
def git(root,*args):
    r=subprocess.run(["git","--no-optional-locks","-C",str(root),*args],capture_output=True,timeout=120)
    require(r.returncode==0,"Git command failed")
    return r.stdout
def load_manifest(kit):
    path=kit/"SHA256SUMS.txt"
    require(path.is_file() and sha(path)==MANIFEST,"Trusted 05H.1 kit checksum manifest")
    result={}
    for line in path.read_text(encoding="utf-8").splitlines():
        m=re.fullmatch(r"([a-f0-9]{64})  (.+)",line)
        require(m is not None,"Malformed manifest")
        digest,name=m.groups(); rel=PurePosixPath(name)
        require(not rel.is_absolute() and ".." not in rel.parts and ":" not in name and chr(92) not in name and rel.as_posix()==name and name not in result,"Unsafe manifest path")
        result[name]=digest
    require(len(result)==206,"Expected exact kit inventory")
    return result
def main():
    ap=argparse.ArgumentParser(description="Prepare external PizzaShop build context")
    ap.add_argument("--kit",type=Path,required=True)
    ap.add_argument("--output",type=Path,required=True)
    args=ap.parse_args()
    root=Path(__file__).resolve().parents[1]
    require(Path(git(root,"rev-parse","--show-toplevel").decode().strip()).resolve()==root,"Project root")
    require(not git(root,"status","--porcelain","--untracked-files=all","--",*PATHS).strip(),"Runtime source must be clean; only committed source is used")
    head=git(root,"rev-parse","HEAD").decode().strip()
    require(re.fullmatch(r"[a-f0-9]{40}",head),"Valid source commit")
    kit=args.kit.resolve(); target=args.output.resolve()
    require(kit.is_dir() and not kit.is_relative_to(root),"Kit outside repository")
    require(target.parent.is_dir() and not target.exists() and not args.output.is_symlink() and not target.is_relative_to(root) and not target.is_relative_to(kit),"New output directory outside repository and kit")
    manifest=load_manifest(kit)
    assets=("Dockerfile",".dockerignore","requirements-build-lock.txt","requirements-deployment-lock.txt")
    # Use reviewed recipes and locks, requiring their bytes to match the verified kit.
    for n in assets:
        require((root/n).is_file() and not (root/n).is_symlink() and sha(root/n)==manifest["build/app/"+n],"Reviewed build input | "+n)
    wheelmeta=kit/"build"/"wheel-inventory.json"
    require(sha(wheelmeta)==manifest["build/wheel-inventory.json"],"Verified wheel inventory")
    inventory=json.loads(wheelmeta.read_text(encoding="utf-8"))
    require(len(inventory)==23 and "pip" in inventory,"23 exact wheels")
    lock={}
    for af in ("requirements-build-lock.txt","requirements-deployment-lock.txt"):
        for line in (root/af).read_text(encoding="utf-8").splitlines():
            m=re.fullmatch(r"([a-z0-9-]+)==([a-zA-Z0-9_.+!-]+) --hash=sha256:([a-f0-9]{64})",line)
            require(m is not None,"Exact hash locked requirement")
            name,version,digest=m.groups()
            require(name not in lock,"No duplicate pin")
            lock[name]=(version,digest)
    require(set(lock)==set(inventory),"Wheel and lock inventory agree")
    archive=git(root,"archive","--format=zip",head,"--",*PATHS)
    with tempfile.TemporaryDirectory(prefix=".pizzashop-context-",dir=target.parent) as temp:
        out=Path(temp)/"context"; out.mkdir()
        with zipfile.ZipFile(io.BytesIO(archive)) as z:
            seen=set()
            for item in z.infolist():
                p=PurePosixPath(item.filename)
                require(not p.is_absolute() and ".." not in p.parts and p.parts and p.parts[0] in PATHS and not stat.S_ISLNK(item.external_attr>>16),"Safe archive entry")
                if item.is_dir(): continue
                require(p not in seen and not any(x.startswith(".env") or x in EXCLUDE for x in p.parts) and p.suffix.lower() not in {".db",".sqlite",".sqlite3",".pem",".key",".p12",".pfx"},"No local data/key or duplicate source entry")
                seen.add(p)
                dest=out.joinpath(*p.parts); dest.parent.mkdir(parents=True,exist_ok=True)
                with dest.open("xb") as f: f.write(z.read(item))
        require(all((out/n).exists() for n in PATHS),"All required source paths")
        for n in assets:
            shutil.copyfile(root/n,out/n)
            require(sha(out/n)==manifest["build/app/"+n],"Copied exact build input")
        (out/"wheelhouse").mkdir()
        names=set()
        for name,(version,digest) in sorted(lock.items()):
            item=inventory[name]
            filename=item["filename"]
            require(re.fullmatch(r"[a-zA-Z0-9_.+-]+\.whl",filename) and filename not in names and item["name"]==name and item["version"]==version and item["sha256"]==digest,"Verified wheel identity")
            source=kit/"build"/"app"/"wheelhouse"/filename
            require(source.is_file() and not source.is_symlink() and sha(source)==digest and manifest["build/app/wheelhouse/"+filename]==digest,"Exact kit wheel")
            shutil.copyfile(source,out/"wheelhouse"/filename)
            require(sha(out/"wheelhouse"/filename)==digest,"Copied exact wheel")
            names.add(filename)
        require(git(root,"rev-parse","HEAD").decode().strip()==head and not git(root,"status","--porcelain","--untracked-files=all","--",*PATHS).strip(),"Runtime source checkpoint preserved")
        require(not target.exists(),"Output path is still available")
        out.rename(target)
    print("BUILD_CONTEXT="+str(target))
    print("SOURCE_COMMIT="+head)
    print("EXACT_WHEELS=23/23")
    print("IMAGE_BUILD=NOT_PERFORMED")
    print("PRODUCTION_RELEASE=NO_GO")
if __name__=="__main__":
    main()

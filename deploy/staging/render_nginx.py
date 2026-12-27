
# Render the validated local-only virtual host. No Docker or system changes.
import argparse
from pathlib import Path

def main():
    parser=argparse.ArgumentParser(description="Render PizzaShop local staging Nginx configuration")
    parser.add_argument("--https-port",required=True,type=int)
    parser.add_argument("--output",required=True,type=Path)
    args=parser.parse_args()
    if not 1024<=args.https_port<=65535:
        parser.error("Use an unprivileged HTTPS loopback port")
    template=Path(__file__).with_name("nginx.conf.template").read_bytes()
    marker=b"__HTTPS_PORT__"
    if template.count(marker)!=2:
        raise SystemExit("Unexpected template marker count")
    result=template.replace(marker,str(args.https_port).encode("ascii"))
    if not args.output.parent.is_dir() or args.output.exists() or args.output.is_symlink():
        raise SystemExit("Output parent must exist and output must not already exist")
    with args.output.open("xb") as f: f.write(result)
    print("NGINX_CONFIG_RENDERED=YES")

if __name__=="__main__":
    main()


upload or download  from ftp server:
1. install `lftp`
MacOS: brew install lftp
Linux (Ubuntu/Debian): sudo apt update && sudo apt install lftp -y

2. login ftp server
lftp -u ftp_fgc_gwang ftp.lisanwanglab.org
>password


1. if ls: Fatal error: Certificate verification: certificate has expired (AB:77:26:6C:7C:E2:97:60:3B:47:AC:7A:59:DF:4F:08:10:FD:2C:0E)
lftp ftp_fgc_gwang@ftp.lisanwanglab.org:~> set ssl:verify-certificate no

1. Navigate to the path you want to transfer data
cd ... and confirm the path, e.g.:
ftp://ftp_fgc_gwang@ftp.lisanwanglab.org/ftp_fgc_xqtl/<ftp_path>/

1. Upload from local to FTP (2 examples): 
2) Execute this line in your local terminal
# from AWS to FTP: this is an example using our AWS, you can change to your AWS command
aws s3 sync --acl bucket-owner-full-control --region us-east-1 s3://statfungen/ftp_fgc_xqtl/analysis_result/single_context/MiGA_eQTL/fine_mapping_susie_original/fine_mapping/ s3://wanglab-ftpsite/ftp_fgc_xqtl/analysis_result_2025/finemapping_twas/MiGA/MiGA_SuSiE/ --copy-props none
OR
1) Execute on FTP:
# from your local PC folder to FTP: 
cd ftp_fgc_xqtl/<ftp_path>
mkdir <new_folder>
mirror -R "your_local_path" "<new_folder>"






```bash
lftp -u ftp_fgc_gwang ftp.lisanwanglab.org
set ssl:verify-certificate no
cd ftp_fgc_xqtl
cd rss_ld_sketch
mirror chr21 /Users/phoebel/Downloads/LD_sketch # 下载文件夹到本地
get ld_meta_file.tsv -o /Users/phoebel/Downloads/LD_sketch # 下载单个文件到本地

```


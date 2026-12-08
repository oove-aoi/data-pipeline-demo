# 負責 SFTP 連線與檔案上傳
import os
import shutil
import paramiko


def upload_to_sftp(
    local_file_path: str,
    host: str = "localhost",
    port: int = 2222,
    username: str = "demo_user",
    password: str = "demo_pass",
    remote_dir: str = "/upload",
    archive_dir: str = "./archive",
) -> None:
    if not os.path.exists(local_file_path):
        raise FileNotFoundError(f"找不到本地檔案: {local_file_path}")

    filename = os.path.basename(local_file_path)
    remote_path = f"{remote_dir}/{filename}"

    transport = None
    sftp = None

    try:
        transport = paramiko.Transport((host, port))
        transport.connect(username=username, password=password)
        sftp = paramiko.SFTPClient.from_transport(transport)

        # 上傳檔案至 SFTP
        sftp.put(local_file_path, remote_path)
        print(f"[Success] 檔案已成功上傳至 SFTP: {remote_path}")

        # 上傳成功後，移至本地 archive 資料夾
        os.makedirs(archive_dir, exist_ok=True)
        archive_path = os.path.join(archive_dir, filename)
        shutil.move(local_file_path, archive_path)
        print(f"[Success] 本地檔案已歸檔至: {archive_path}")

    except Exception as e:
        print(f"[Error] SFTP 傳輸過程發生錯誤: {e}")
        raise
    finally:
        if sftp:
            sftp.close()
        if transport:
            transport.close()
import schedule
import time
from config import *
from db_backup import DatabaseBackup
from onedrive_upload import OneDriveUploader
import os

def backup_job():
    """执行备份任务"""
    print("开始备份...")
    
    # 创建数据库备份
    backup = DatabaseBackup(MYSQL_HOST, MYSQL_USER, MYSQL_PASSWORD, MYSQL_DATABASE)
    backup_file = backup.create_backup()
    
    if backup_file:
        # 上传到OneDrive
        uploader = OneDriveUploader(CLIENT_ID, CLIENT_SECRET, TENANT_ID)
        if uploader.upload_file(backup_file):
            print(f"备份成功上传到OneDrive: {backup_file}")
            # 删除本地备份文件
            os.remove(backup_file)
        else:
            print("上传到OneDrive失败")
    else:
        print("备份创建失败")

def main():
    # 设置每天凌晨2点执行备份
    schedule.every().day.at("02:00").do(backup_job)
    
    # 运行调度器
    while True:
        schedule.run_pending()
        time.sleep(60)

if __name__ == "__main__":
    main() 
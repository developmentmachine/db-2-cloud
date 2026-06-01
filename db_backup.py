import mysql.connector
import os
from datetime import datetime
import subprocess

class DatabaseBackup:
    def __init__(self, host, user, password, database):
        self.host = host
        self.user = user
        self.password = password
        self.database = database
        
    def create_backup(self):
        """创建数据库备份"""
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        backup_file = f'backup_{self.database}_{timestamp}.sql'
        
        # 使用mysqldump创建备份
        command = [
            'mysqldump',
            f'--host={self.host}',
            f'--user={self.user}',
            f'--password={self.password}',
            self.database,
            f'--result-file={backup_file}'
        ]
        
        try:
            subprocess.run(command, check=True)
            return backup_file
        except subprocess.CalledProcessError as e:
            print(f"备份创建失败: {str(e)}")
            return None 
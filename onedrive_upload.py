from O365 import Account
import os

class OneDriveUploader:
    def __init__(self, client_id, client_secret, tenant_id):
        self.client_id = client_id
        self.client_secret = client_secret
        self.tenant_id = tenant_id
        
    def authenticate(self):
        """认证OneDrive"""
        credentials = (self.client_id, self.client_secret)
        account = Account(credentials, tenant_id=self.tenant_id)
        if account.authenticate():
            return account
        return None
        
    def upload_file(self, file_path, folder_name='database_backups'):
        """上传文件到OneDrive"""
        try:
            account = self.authenticate()
            if not account:
                raise Exception("OneDrive认证失败")
                
            storage = account.storage()
            drive = storage.get_default_drive()
            
            # 确保目标文件夹存在
            folder = drive.create_folder(folder_name)
            
            # 上传文件
            file_name = os.path.basename(file_path)
            with open(file_path, 'rb') as upload:
                folder.upload_file(content=upload, item_name=file_name)
                
            return True
        except Exception as e:
            print(f"上传失败: {str(e)}")
            return False 
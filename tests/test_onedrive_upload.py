import unittest
from unittest.mock import patch, MagicMock
from onedrive_upload import OneDriveUploader
import os

class TestOneDriveUploader(unittest.TestCase):
    def setUp(self):
        self.uploader = OneDriveUploader(
            client_id='test_client_id',
            client_secret='test_client_secret',
            tenant_id='test_tenant_id'
        )

    @patch('O365.Account')
    def test_authenticate_success(self, mock_account):
        # 配置mock
        mock_account.return_value.authenticate.return_value = True
        
        # 执行认证
        result = self.uploader.authenticate()
        
        # 验证结果
        self.assertIsNotNone(result)
        mock_account.assert_called_once_with(
            ('test_client_id', 'test_client_secret'),
            tenant_id='test_tenant_id'
        )

    @patch('O365.Account')
    def test_authenticate_failure(self, mock_account):
        # 配置mock
        mock_account.return_value.authenticate.return_value = False
        
        # 执行认证
        result = self.uploader.authenticate()
        
        # 验证结果
        self.assertIsNone(result)

    @patch('O365.Account')
    def test_upload_file_success(self, mock_account):
        # 创建临时测试文件
        test_file = 'test_backup.sql'
        with open(test_file, 'w') as f:
            f.write('test data')
        
        try:
            # 配置mock
            mock_account.return_value.authenticate.return_value = True
            mock_storage = MagicMock()
            mock_drive = MagicMock()
            mock_folder = MagicMock()
            
            mock_account.return_value.storage.return_value = mock_storage
            mock_storage.get_default_drive.return_value = mock_drive
            mock_drive.create_folder.return_value = mock_folder
            
            # 执行上传
            result = self.uploader.upload_file(test_file)
            
            # 验证结果
            self.assertTrue(result)
            mock_drive.create_folder.assert_called_once_with('database_backups')
            mock_folder.upload_file.assert_called_once()
            
        finally:
            # 清理测试文件
            if os.path.exists(test_file):
                os.remove(test_file)

    def test_upload_file_nonexistent(self):
        # 测试上传不存在的文件
        result = self.uploader.upload_file('nonexistent_file.sql')
        self.assertFalse(result) 
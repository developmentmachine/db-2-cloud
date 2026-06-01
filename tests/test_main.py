import unittest
from unittest.mock import patch, MagicMock
from main import backup_job

class TestMain(unittest.TestCase):
    @patch('main.DatabaseBackup')
    @patch('main.OneDriveUploader')
    @patch('os.remove')
    def test_backup_job_success(self, mock_remove, mock_uploader, mock_backup):
        # 配置mock
        mock_backup.return_value.create_backup.return_value = 'test_backup.sql'
        mock_uploader.return_value.upload_file.return_value = True
        
        # 执行备份任务
        backup_job()
        
        # 验证调用
        mock_backup.return_value.create_backup.assert_called_once()
        mock_uploader.return_value.upload_file.assert_called_once_with('test_backup.sql')
        mock_remove.assert_called_once_with('test_backup.sql')

    @patch('main.DatabaseBackup')
    @patch('main.OneDriveUploader')
    @patch('os.remove')
    def test_backup_job_backup_failure(self, mock_remove, mock_uploader, mock_backup):
        # 配置mock - 备份失败
        mock_backup.return_value.create_backup.return_value = None
        
        # 执行备份任务
        backup_job()
        
        # 验证调用
        mock_backup.return_value.create_backup.assert_called_once()
        mock_uploader.return_value.upload_file.assert_not_called()
        mock_remove.assert_not_called()

    @patch('main.DatabaseBackup')
    @patch('main.OneDriveUploader')
    @patch('os.remove')
    def test_backup_job_upload_failure(self, mock_remove, mock_uploader, mock_backup):
        # 配置mock - 上传失败
        mock_backup.return_value.create_backup.return_value = 'test_backup.sql'
        mock_uploader.return_value.upload_file.return_value = False
        
        # 执行备份任务
        backup_job()
        
        # 验证调用
        mock_backup.return_value.create_backup.assert_called_once()
        mock_uploader.return_value.upload_file.assert_called_once_with('test_backup.sql')
        mock_remove.assert_not_called() 
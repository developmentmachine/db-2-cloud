import unittest
from unittest.mock import patch, MagicMock
from db_backup import DatabaseBackup

class TestDatabaseBackup(unittest.TestCase):
    def setUp(self):
        self.backup = DatabaseBackup(
            host='test_host',
            user='test_user',
            password='test_password',
            database='test_db'
        )

    @patch('subprocess.run')
    def test_create_backup_success(self, mock_run):
        # 配置mock
        mock_run.return_value = MagicMock(returncode=0)
        
        # 执行备份
        result = self.backup.create_backup()
        
        # 验证结果
        self.assertIsNotNone(result)
        self.assertTrue(result.startswith('backup_test_db_'))
        self.assertTrue(result.endswith('.sql'))
        
        # 验证mysqldump命令调用
        mock_run.assert_called_once()
        args = mock_run.call_args[0][0]
        self.assertEqual(args[0], 'mysqldump')
        self.assertEqual(args[1], '--host=test_host')
        self.assertEqual(args[2], '--user=test_user')
        self.assertEqual(args[3], '--password=test_password')
        self.assertEqual(args[4], 'test_db')

    @patch('subprocess.run')
    def test_create_backup_failure(self, mock_run):
        # 配置mock抛出异常
        mock_run.side_effect = Exception("Backup failed")
        
        # 执行备份
        result = self.backup.create_backup()
        
        # 验证结果
        self.assertIsNone(result) 
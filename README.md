# db-2-cloud

这是一个自动化的数据库备份工具，旨在提供简单可靠的方案将数据库备份安全地上传到云存储。目前已支持 MySQL 备份并同步至 OneDrive，未来将计划支持更多数据库类型和云存储端。

## 功能特点

- **多端扩展**: 架构设计易于扩展，未来可支持阿里云 OSS、AWS S3 等更多云端。

- **定时备份**: 使用 `schedule` 库，默认每天凌晨 2 点自动执行备份任务。
- **安全可靠**: 使用 `mysqldump` 生成标准的 `.sql` 备份文件。
- **云端存储**: 集成 OneDrive (Microsoft Graph API)，将备份文件自动上传至指定文件夹。
- **自动清理**: 上传成功后自动删除本地备份文件，节省磁盘空间。
- **环境隔离**: 使用 `.env` 文件管理敏感配置信息（如数据库密码和 API 密钥）。

## 核心依赖

- Python 3.x
- `mysql-connector-python`: (可选，用于其他数据库操作)
- `O365`: 用于与 Microsoft Graph API 交互。
- `schedule`: 任务调度框架。
- `python-dotenv`: 加载环境变量。
- 系统需安装 `mysqldump` 命令行工具。

## 快速开始

### 1. 克隆项目

```bash
git clone <repository-url>
cd db-backup
```

### 2. 安装 Python 依赖

建议使用虚拟环境：

```bash
python -m venv venv
source venv/bin/activate  # Windows 使用 venv\Scripts\activate
pip install schedule O365 python-dotenv mysql-connector-python
```

### 3. 配置环境变量

项目根目录下创建一个 `.env` 文件，并填写以下配置：

```env
# MySQL 配置
MYSQL_HOST=localhost
MYSQL_USER=your_username
MYSQL_PASSWORD=your_password
MYSQL_DATABASE=your_database_name

# OneDrive 配置 (Azure AD 注册的应用信息)
ONEDRIVE_CLIENT_ID=your_client_id
ONEDRIVE_CLIENT_SECRET=your_client_secret
ONEDRIVE_TENANT_ID=your_tenant_id
```

> **注意**: 你需要在 [Azure Portal](https://portal.azure.com/) 注册一个应用，并授予 `Files.ReadWrite.All` 权限以获取 Client ID 和 Secret。

### 4. 运行备份脚本

```bash
python main.py
```

第一次运行 `OneDriveUploader.authenticate()` 时，控制台会提示你访问一个 URL 并进行授权。授权成功后，它会生成一个 `o365_token.txt` 文件用于后续的自动认证。

## 项目结构

```text
db-backup/
├── main.py              # 程序入口，负责任务调度
├── db_backup.py         # 数据库备份逻辑类 (DatabaseBackup)
├── onedrive_upload.py   # OneDrive 上传逻辑类 (OneDriveUploader)
├── config.py            # 配置加载脚本
├── .env                 # 环境变量配置文件 (需自行创建)
└── tests/               # 单元测试目录
```

## 测试

项目使用 `pytest` 进行测试。你可以通过以下命令运行测试：

```bash
pytest
```

## 许可证

[MIT License](LICENSE)

from django.conf import settings
from pathlib import Path
import semver
import tomllib

package_file = Path(settings.BASE_DIR) / 'pyproject.toml'
version = tomllib.loads(package_file.read_text(encoding='utf-8'))["project"]["version"]

SERVER_VERSION = semver.Version.parse(version)
LOGIN_URL = '/auth/login?autoLaunch=0'

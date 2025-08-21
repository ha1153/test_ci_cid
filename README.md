
# EB Django Test (Elastic Beanstalk + GitHub Actions + MySQL)

테스트용 Django 프로젝트입니다. EB(Python 3.x on AL2)에 배포되며, MySQL(RDS) 사용을 가정합니다.

## 로컬 실행(선택)
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
export DJANGO_SECRET_KEY=dev
export DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1
export DB_NAME=db.sqlite3
python manage.py migrate
python manage.py runserver
```
(기본 설정은 MySQL이지만, CI는 sqlite로 동작하도록 구성되어 있습니다.)

## EB 배포 준비
- AWS 콘솔에서 EB 애플리케이션/환경 생성 (Python 3.x on Amazon Linux 2)
- RDS MySQL 준비 후 EB 인스턴스 보안그룹에서 3306 허용
- EB 환경 변수 설정: `DJANGO_DEBUG=0`, `DJANGO_SECRET_KEY`, `DJANGO_ALLOWED_HOSTS`, `DB_HOST/DB_PORT/DB_NAME/DB_USER/DB_PASSWORD`

## GitHub Actions Secrets
- `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_REGION`
- `EB_APP_NAME`, `EB_ENV_NAME`

## 배포
- main 브랜치로 push → CI 통과 → EB로 자동 배포

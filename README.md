# DevOps Starter Stack (Nginx + FastAPI + PostgreSQL)

[![CI & Container Security Scan](https://github.com/ekremeness/devops-starter-stack/actions/workflows/ci.yml/badge.svg)](https://github.com/ekremeness/devops-starter-stack/actions/workflows/ci.yml)

Docker, Docker Compose, Reverse Proxy, GitHub Actions CI/CD ve temel DevSecOps (Trivy) pratiklerini öğrenmek ve sergilemek için hazırlanmış 3 katmanlı uygulama altyapısı.

## Mimari

```
[Kullanici / Tarayici]
          |
          v  (Port 8080)
     [  Nginx  ]  <-- Reverse Proxy (disariya acik tek servis)
          |
          v  (Docker ic agi: backend-net, Port 8000)
     [ FastAPI ]  <-- Multi-stage build, non-root kullanici (appuser)
          |
          v  (Docker ic agi: backend-net, Port 5432)
   [ PostgreSQL ] <-- Kalici veri (pgdata volume) + healthcheck
```

## Öne Çıkan DevOps Pratikleri
- **Multi-stage Docker Build:** Daha küçük ve güvenli uygulama imajı.
- **Non-root Container:** API konteyneri `root` yerine `appuser` ile çalışır.
- **Ağ İzolasyonu:** `api` ve `db` dış dünyaya kapalıdır; sadece `nginx` üzerinden erişilir.
- **Healthcheck & Bağımlılık Yönetimi:** API, PostgreSQL gerçekten hazır olmadan başlamaz.
- **Kalıcı Veri (Volume):** Konteynerler silinse bile veritabanı verileri kaybolmaz.

## Çalıştırma

```bash
# 1. Ortam degiskenlerini kopyala
cp .env.example .env

# 2. Sistemi derle ve arka planda baslat
docker compose up -d --build

# 3. Calisan konteynerleri gor
docker compose ps
```

## Test Etme

Tarayıcıdan veya terminalden şu adreslere istek at:
- `http://localhost:8080/` → API karşılama mesajı
- `http://localhost:8080/health` → Veritabanı bağlantı kontrolü
- `http://localhost:8080/visits` → Her yenilemede PostgreSQL'deki ziyaretçi sayacı artar

## Günlük Pratik Komutları

```bash
# Canli loglari izle
docker compose logs -f

# API konteynerinin icine gir ve hangi kullaniciyla calistigini gor
docker exec -it devops-api whoami

# Sistemi durdur (veriler korunur)
docker compose down

# Sistemi ve veritabani verilerini tamamen temizle
docker compose down -v
```

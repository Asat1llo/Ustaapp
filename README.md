# Usta App - Marketplace Platform

Ikki tomonlama marketplace platformasi: mijozlar va ustalar uchun.

## Texnologiya Stack

### Frontend
- Next.js 14+ (App Router)
- TypeScript
- shadcn/ui + Tailwind CSS
- Zustand (state management)
- TanStack Query
- Socket.io-client
- Mapbox GL JS

### Backend
- Django 5+ + DRF
- PostgreSQL 15+ (PostGIS)
- Redis
- Django Channels (WebSocket)
- Celery
- JWT Authentication
- AWS S3

## Loyiha Tuzilmasi

```
usta-app/
├── frontend/          # Next.js
├── backend/           # Django
├── docker-compose.yml
└── README.md
```

## Ishga Tushirish

### Docker bilan

```bash
# Barcha servislarni ishga tushirish
docker-compose up -d

# Migratsiyalar
docker-compose exec backend python manage.py migrate

# Superuser yaratish
docker-compose exec backend python manage.py createsuperuser

# Frontend: http://localhost:3000
# Backend API: http://localhost:8000/api
# Admin: http://localhost:8000/admin
```

### Local Development

#### Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

#### Frontend
```bash
cd frontend
npm install
npm run dev
```

## Muhit O'zgaruvchilari

### Backend (.env)
```env
SECRET_KEY=your-secret-key
DEBUG=True
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/usta_db
REDIS_URL=redis://localhost:6379/0
AWS_ACCESS_KEY_ID=...
AWS_SECRET_ACCESS_KEY=...
AWS_STORAGE_BUCKET_NAME=usta-app-media
TWILIO_ACCOUNT_SID=...
TWILIO_AUTH_TOKEN=...
TWILIO_PHONE_NUMBER=+1234567890
```

### Frontend (.env.local)
```env
NEXT_PUBLIC_API_URL=http://localhost:8000/api
NEXT_PUBLIC_WS_URL=ws://localhost:8000/ws
NEXT_PUBLIC_MAPBOX_TOKEN=your_mapbox_token
NEXT_PUBLIC_APP_NAME=Usta App
```

## API Endpoints

- Auth: `/api/auth/`
- Users: `/api/users/`
- Tasks: `/api/tasks/`
- Offers: `/api/tasks/{id}/offers/`
- Ratings: `/api/ratings/`
- Chat: `/ws/chat/{room_id}/`
- Notifications: `/api/notifications/`

## Xususiyatlar

- OTP autentifikatsiya (SMS)
- Real-time chat
- Geolokatsiya (PostGIS)
- Push bildirishnomalar
- Reyting tizimi
- To'lov integratsiyasi
- Admin panel

## Litsenziya

MIT

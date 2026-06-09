# CollectorPlace

A full-stack application with Nuxt 4, Vue 3, Vuetify, FastAPI, and MongoDB.

## Tech Stack

### Frontend (Web)
- **Nuxt 4** - Vue.js framework
- **Vue 3** - Progressive JavaScript framework
- **Vuetify 4** - Material Design component framework
- **Pinia** - State management
- **TypeScript** - Type safety

### Backend (API)
- **FastAPI** - Modern Python web framework
- **Uvicorn** - ASGI server
- **Motor** - Async MongoDB driver
- **Pydantic** - Data validation

### Database
- **MongoDB 8.0** - NoSQL database

## Docker Setup (Recommended)

The easiest way to run the entire stack is using Docker Compose:

```bash
# Start all services (caddy, web, api, mongodb)
docker-compose up

# Start in detached mode
docker-compose up -d

# Stop all services
docker-compose down

# Rebuild containers
docker-compose up --build
```

Services will be available at:
- **Web**: http://localhost:20000
- **API Docs**: http://localhost:20000/docs
- **API ReDoc**: http://localhost:20000/redoc
- **API Direct**: http://localhost:20000/api/
- **MongoDB**: localhost:27018

## Local Development (Without Docker)

### Prerequisites
- Node.js 24+
- Python 3.13+
- MongoDB 8.0+

### Setup

1. Install frontend dependencies:
```bash
npm install
```

2. Install backend dependencies:
```bash
pip install -r api/requirements.txt
```

3. Start MongoDB (if not using Docker)

4. Start the API server:
```bash
uvicorn api.main:app --reload --port 8000
```

5. Start the web server:
```bash
npm run dev
```

## Project Structure

```
.
├── api/                    # FastAPI backend
│   ├── main.py            # API entry point
│   ├── routers/           # API routes
│   └── requirements.txt   # Python dependencies
├── app/                   # Nuxt application
├── stores/                # Pinia stores
├── plugins/               # Nuxt plugins (Vuetify)
├── docker-compose.yml     # Docker orchestration
├── Caddyfile              # Caddy reverse proxy config
├── Dockerfile.web         # Web container
└── Dockerfile.api         # API container
```

## Authentication

The app includes a complete authentication system with:
- Email/password registration and login
- Social authentication (GitHub, Google)
- Protected routes and session management

### Setup OAuth Providers (Optional)

1. **GitHub OAuth**:
   - Go to https://github.com/settings/developers
   - Create a new OAuth App
   - Set callback URL to: `http://localhost:3000/api/auth/callback/github`
   - Add credentials to `.env`

2. **Google OAuth**:
   - Go to https://console.cloud.google.com
   - Create OAuth 2.0 credentials
   - Set authorized redirect URI to: `http://localhost:3000/api/auth/callback/google`
   - Add credentials to `.env`

3. **Generate AUTH_SECRET**:
   ```bash
   openssl rand -base64 32
   ```

### Using Authentication

```vue
<script setup lang="ts">
const { data: session, status, signIn, signOut } = useAuth()

// Check if user is authenticated
if (status.value === 'authenticated') {
  console.log('User:', session.value?.user)
}

// Sign out
const handleSignOut = () => signOut()
</script>
```

## Code Quality & Linting

The project uses **ESLint** with Nuxt's official configuration and **Prettier** for consistent code formatting.

### Available Commands

```bash
# Check for linting errors
npm run lint

# Fix linting errors automatically
npm run lint:fix

# Format all files with Prettier
npm run format

# Check formatting without making changes
npm run format:check
```

### VS Code Setup

The project includes VS Code settings for automatic formatting on save. Install the recommended extensions:
- ESLint
- Prettier
- Volar (Vue Language Features)

### Code Style

- **Single quotes** for strings
- **No semicolons**
- **2 spaces** for indentation
- **100 character** line length
- **ES5 trailing commas**

## Using Pinia Stores

Example usage in a Vue component:

```vue
<script setup lang="ts">
import { useItemsStore } from '~/stores/items'

const itemsStore = useItemsStore()

onMounted(() => {
  itemsStore.fetchItems()
})
</script>
```

## API Endpoints

- `GET /api/items/` - List all items
- `POST /api/items/` - Create new item
- `GET /api/items/{id}` - Get item by ID
- `DELETE /api/items/{id}` - Delete item

Visit http://localhost:8000/docs for interactive API documentation.

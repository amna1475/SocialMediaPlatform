# Setup Instructions for Instagram-like Social Media Platform

## Prerequisites

- Python 3.8+
- Node.js 16+
- PostgreSQL database
- pip (Python package manager)
- npm (Node package manager)

## Backend Setup

1. **Navigate to backend directory:**
   ```bash
   cd backend
   ```

2. **Create a virtual environment (recommended):**
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On Mac/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up PostgreSQL database:**
   - Create a database named `socialmedia` (or update the connection string in `app/database.py`)
   - Update the database connection string in `backend/app/database.py`:
     ```python
     DATABASE_URL = "postgresql+psycopg2://username:password@localhost:port/database_name"
     ```

5. **Run database migrations:**
   ```bash
   # Run Alembic migrations
   alembic upgrade head
   
   # Or manually run the SQL migration for is_admin column
   psql -U postgres -d socialmedia -f migration_add_is_admin.sql
   ```

6. **Start the backend server:**
   ```bash
   uvicorn app.main:app --reload --port 8000
   ```

   The API will be available at `http://localhost:8000`
   API documentation: `http://localhost:8000/docs`

## Frontend Setup

1. **Navigate to frontend directory:**
   ```bash
   cd frontend
   ```

2. **Install dependencies:**
   ```bash
   npm install
   ```

3. **Start the development server:**
   ```bash
   npm run dev
   ```

   The frontend will be available at `http://localhost:5173`

## Database Migration

If you need to add the `is_admin` column manually:

```sql
ALTER TABLE users ADD COLUMN IF NOT EXISTS is_admin BOOLEAN DEFAULT FALSE NOT NULL;
```

## Testing the Application

1. **Start both backend and frontend servers**

2. **Register a new user:**
   - Go to `http://localhost:5173`
   - Click "Sign Up"
   - Fill in username, email, and password
   - You'll be automatically logged in

3. **Create a post:**
   - After logging in, you'll see the home feed
   - Click on the "What's on your mind?" area or the + button
   - Enter your post text and submit

4. **Test features:**
   - Like posts
   - Comment on posts
   - View profiles
   - Delete your own posts
   - Follow/unfollow users

## Admin Access

To make a user an admin, run this SQL query:

```sql
UPDATE users SET is_admin = TRUE WHERE user_id = <user_id>;
```

Admins can:
- Delete any user's posts
- Access admin panel (if implemented)

## API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login user

### Posts
- `GET /api/posts/` - Get all posts
- `POST /api/posts/` - Create new post (requires auth)
- `GET /api/posts/{post_id}` - Get specific post
- `PUT /api/posts/{post_id}` - Update post (owner or admin only)
- `DELETE /api/posts/{post_id}` - Delete post (owner or admin only)
- `GET /api/posts/user/{user_id}` - Get user's posts

### Users
- `GET /api/users/me` - Get current user profile (requires auth)
- `GET /api/users/{user_id}` - Get user profile
- `PUT /api/users/update` - Update profile (requires auth)

### Comments
- `GET /api/comments/{post_id}` - Get comments for a post
- `POST /api/comments/` - Add comment (requires auth)
- `DELETE /api/comments/{comment_id}` - Delete comment (owner or admin only)

### Likes
- `POST /api/likes/{post_id}` - Like a post (requires auth)
- `DELETE /api/likes/{post_id}` - Unlike a post (requires auth)

## Troubleshooting

### Backend Issues

1. **Database connection error:**
   - Check PostgreSQL is running
   - Verify database credentials in `app/database.py`
   - Ensure database exists

2. **Import errors:**
   - Make sure virtual environment is activated
   - Reinstall dependencies: `pip install -r requirements.txt`

3. **Port already in use:**
   - Change port in uvicorn command: `--port 8001`

### Frontend Issues

1. **API connection errors:**
   - Ensure backend is running on port 8000
   - Check CORS settings in `backend/app/main.py`
   - Verify API_BASE_URL in `frontend/src/services/api.js`

2. **Module not found:**
   - Run `npm install` again
   - Clear node_modules and reinstall

## Environment Variables (Optional)

Create a `.env` file in the backend directory:

```
DATABASE_URL=postgresql+psycopg2://user:password@localhost:5432/socialmedia
SECRET_KEY=your_secret_key_here
```

Update `app/database.py` and `app/utils/jwt_handler.py` to use environment variables.

## Production Deployment

1. Set `SECRET_KEY` to a secure random string
2. Update CORS origins in `app/main.py` to your frontend domain
3. Use environment variables for database credentials
4. Set up proper error logging
5. Use a production ASGI server like Gunicorn with Uvicorn workers


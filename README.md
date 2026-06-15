# Social Media App

A modern social media application built with FastAPI and SQLAlchemy.

## Features

- **User Authentication**: Secure user registration and login
- **Posts**: Create, read, update, and delete posts
- **Comments**: Add comments to posts
- **Likes**: Like and unlike posts
- **Database**: Persistent data storage with SQLAlchemy ORM

## Tech Stack

- **Backend**: [FastAPI](https://fastapi.tiangolo.com/) - Modern, fast web framework
- **Database**: SQLAlchemy ORM with relational database support
- **Authentication**: JWT-based authentication
- **Validation**: Pydantic for data validation

## Project Structure

```
social_media_app/
├── auth.py              # Authentication logic
├── database.py          # Database configuration
├── main.py              # Application entry point
├── models.py            # SQLAlchemy models
├── schemas.py           # Pydantic schemas for validation
├── requirements.txt     # Project dependencies
└── routers/
    ├── __init__.py
    ├── auth_router.py       # Authentication endpoints
    ├── comments_router.py   # Comments endpoints
    ├── likes_router.py      # Likes endpoints
    └── posts_router.py      # Posts endpoints
```

## Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd social_media_app
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   Create a `.env` file with your configuration:
   ```
   DATABASE_URL=sqlite:///./test.db
   SECRET_KEY=your-secret-key-here
   ```

## Usage

1. **Start the application**
   ```bash
   uvicorn main:app --reload
   ```

2. **Access the API**
   - API Documentation: `http://localhost:8000/docs`
   - Alternative Documentation: `http://localhost:8000/redoc`

3. **Available Endpoints**
   - **Authentication**: `/api/auth/*`
   - **Posts**: `/api/posts/*`
   - **Comments**: `/api/comments/*`
   - **Likes**: `/api/likes/*`

## API Endpoints

### Authentication
- `POST /api/auth/register` - Register a new user
- `POST /api/auth/login` - User login
- `POST /api/auth/logout` - User logout

### Posts
- `GET /api/posts` - Get all posts
- `POST /api/posts` - Create a new post
- `GET /api/posts/{id}` - Get a specific post
- `PUT /api/posts/{id}` - Update a post
- `DELETE /api/posts/{id}` - Delete a post

### Comments
- `GET /api/comments/{post_id}` - Get comments for a post
- `POST /api/comments` - Add a comment
- `DELETE /api/comments/{id}` - Delete a comment

### Likes
- `POST /api/likes` - Like a post
- `DELETE /api/likes/{post_id}` - Unlike a post

## Development

### Running Tests
```bash
pytest
```

### Code Style
```bash
black .
flake8 .
```

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Support

For support, email support@socialmediaapp.com or open an issue in the repository.

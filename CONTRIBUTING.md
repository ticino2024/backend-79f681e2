# Contributing to User Management API

Thank you for your interest in contributing to this project! This document provides guidelines and instructions for contributing.

## Code of Conduct

- Be respectful and inclusive
- Welcome newcomers
- Focus on constructive feedback
- Maintain professionalism

## Getting Started

1. **Fork the repository**
2. **Clone your fork**
   ```bash
   git clone https://github.com/yourusername/project.git
   cd project
   ```
3. **Set up development environment**
   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```
4. **Create a branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

## Development Workflow

### 1. Make Your Changes

- Follow the existing code style
- Write clear, descriptive commit messages
- Keep changes focused and atomic

### 2. Code Style

We use:
- **Black** for code formatting
- **Flake8** for linting
- **MyPy** for type checking

Run formatting and linting:
```bash
make format
make lint
```

### 3. Testing

Write tests for your changes:

```bash
# Run all tests
make test

# Run specific test file
pytest tests/test_your_feature.py

# Run with coverage
pytest --cov=app
```

All tests must pass before submitting a PR.

### 4. Documentation

- Update README.md if needed
- Add docstrings to new functions/classes
- Update API documentation
- Add comments for complex logic

### 5. Commit Your Changes

Use clear, descriptive commit messages:

```bash
git commit -m "Add feature: user email verification"
```

Commit message guidelines:
- Use present tense ("Add feature" not "Added feature")
- First line should be < 72 characters
- Reference issues if applicable

### 6. Push and Create Pull Request

```bash
git push origin feature/your-feature-name
```

Then create a Pull Request on GitHub.

## Pull Request Guidelines

### PR Title

Use a clear, descriptive title:
- `feat: Add email verification`
- `fix: Resolve authentication bug`
- `docs: Update API documentation`
- `test: Add tests for user service`
- `refactor: Improve database queries`

### PR Description

Include:
1. **What**: What changes were made
2. **Why**: Why these changes are needed
3. **How**: How you implemented the changes
4. **Testing**: How you tested the changes
5. **Screenshots**: If applicable

Example:
```markdown
## Description
Added email verification feature for new user registrations.

## Changes
- Added email verification endpoints
- Implemented email sending service
- Added verification token model
- Updated user registration flow

## Testing
- Added unit tests for email service
- Added integration tests for verification flow
- Manually tested email sending

## Related Issues
Closes #123
```

## Code Review Process

1. **Automated Checks**: CI/CD will run tests and linting
2. **Code Review**: Maintainers will review your code
3. **Feedback**: Address any requested changes
4. **Approval**: Once approved, your PR will be merged

## Types of Contributions

### Bug Reports

When reporting bugs, include:
- Clear, descriptive title
- Steps to reproduce
- Expected behavior
- Actual behavior
- Environment details
- Error messages/logs

### Feature Requests

When requesting features, include:
- Clear description
- Use case/motivation
- Proposed implementation (optional)
- Alternatives considered

### Code Contributions

Areas where we welcome contributions:
- Bug fixes
- New features
- Performance improvements
- Documentation
- Tests
- Code refactoring

## Development Guidelines

### Project Structure

Follow the existing structure:
```
app/
  api/          # API routes
  core/         # Core utilities
  db/           # Database models
  schemas/      # Pydantic schemas
  services/     # Business logic
  repositories/ # Data access
```

### Coding Standards

1. **Type Hints**: Use type hints for all functions
   ```python
   async def get_user(user_id: str) -> Optional[User]:
       pass
   ```

2. **Docstrings**: Document all public functions
   ```python
   async def create_user(user_data: UserCreate) -> User:
       """
       Create a new user.
       
       Args:
           user_data: User creation data
           
       Returns:
           Created user
           
       Raises:
           HTTPException: If user already exists
       """
   ```

3. **Async/Await**: Use async for I/O operations
   ```python
   async def fetch_data():
       result = await db.execute(query)
       return result
   ```

4. **Error Handling**: Use appropriate exceptions
   ```python
   if not user:
       raise HTTPException(
           status_code=status.HTTP_404_NOT_FOUND,
           detail="User not found"
       )
   ```

### Testing Guidelines

1. **Test Coverage**: Maintain >70% coverage
2. **Test Organization**: Follow test file structure
3. **Test Naming**: Use descriptive test names
   ```python
   async def test_create_user_success():
   async def test_create_user_duplicate_email():
   ```

4. **Fixtures**: Use pytest fixtures for common setup
5. **Assertions**: Use clear, specific assertions

### Security

- Never commit secrets or credentials
- Use environment variables for configuration
- Validate all inputs
- Follow OWASP guidelines
- Report security issues privately

## Questions?

- Open an issue for questions
- Check existing issues and PRs
- Read the documentation

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

## Thank You!

Your contributions make this project better for everyone!

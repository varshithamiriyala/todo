# AI To-Do List Application

A professional, AI-powered To-Do List application built with **Python**, **Streamlit**, and **SQLite**.

## Features
- **Dashboard**: Overview of tasks, progress, and upcoming deadlines.
- **Tasks**: Full CRUD operations for tasks with rich metadata (priority, due dates, tags).
- **History**: Detailed activity log of all actions.
- **Calendar**: Visual task calendar.
- **Analytics**: Deep insights into productivity and task completion.
- **AI Features**: Auto-categorization, priority suggestions, and daily insights.
- **Export/Import**: Backup and restore data in multiple formats (CSV, JSON, Excel, PDF).
- **Settings**: Customize the application theme and defaults.

## Project Structure
`todo_ai/`
- `app.py`: Main execution script.
- `database.py`: SQLite operations and schema setup.
- `tasks.py`: Task management logic and UI.
- `analytics.py`: Data visualization.
- `ai.py`: Simulated AI features.
- `history.py`: Action logging.

## Installation
1. Ensure you have Python 3.11+ installed.
2. Clone or download the repository.
3. Open a terminal in the project directory.
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Run the application:
   ```bash
   streamlit run app.py
   ```

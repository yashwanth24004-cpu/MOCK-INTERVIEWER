# Mock Interviewer Pro

A desktop interview-practice application for placement and internship preparation, built with Python's standard-library Tkinter.

## Features

- Practice HR, Python, Java, Web Development, General Placement, and Aptitude questions.
- Choose an interview goal, difficulty, and session length.
- Optional hints and session timer.
- Write answers and private notes during each session.
- Receive rule-based feedback and a score after the session.
- Browse the question bank and save useful questions.
- Review past sessions and export reports/history to CSV.
- Store interview history and bookmarks locally on your computer.

## Requirements

- Python 3.9 or newer (recommended).
- Tkinter, which is included with most standard Python installations.
- No third-party Python packages are required.

On some Linux distributions, Tkinter may need to be installed separately (for example, `python3-tk`).

## Run locally

1. Install Python.
2. Download or clone this repository.
3. Open a terminal in the project folder.
4. Run:

   ```bash
   python mock_interviewer_pro.py
   ```

On Windows, you can also try:

```powershell
py mock_interviewer_pro.py
```

## Local data

The application stores its data in your home directory:

- `~/.mock_interviewer_pro/interview_history.json`
- `~/.mock_interviewer_pro/bookmarks.json`

This data is stored locally and is not automatically uploaded anywhere.

## Notes

The interview score and feedback are rule-based checks of answer length, structure, personal phrasing, and focus-word coverage. They are practice guidance, not an AI assessment or a hiring prediction.

## License

No license has been specified. Add a license file if you want to grant others explicit permission to reuse, modify, or distribute this project.

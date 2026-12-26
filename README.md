# AssistantsAI

An early desktop interface for a MySQL database I designed for my university database course. The database stores language model evaluation results. The interface lets users inspect those results without writing SQL.

## What you can explore

- **Model responses and scores.** View each response alongside the metric used to evaluate it and the score it received. Results appear in descending order by score.
- **Evaluation runs.** Look up which model, prompt version and test dataset were used in a run.
- **Database tables.** Browse all ten tables, from projects and test cases to model outputs and scores. Each table has a short description in Ukrainian.

## Project scope

The coursework focused on relational database design. This repository contains the prototype viewer. It reads existing data and does not call language models or calculate new scores.

The interface is in Ukrainian. It uses Python, Tkinter and MySQL Connector/Python. Running it requires a separate MySQL database named `assistantsai` with the coursework tables and the `demo2_allmodels` view. The database setup scripts are not included in this version.

## Database Engine
Postgres

## Database architecture

Design the following entities:

Users
- id
- email
- created_at

  Tasks
- id
- user_id
- description
- status
- created_at
- completed_at

  AgentExecutions
- id
- task_id
- agent_name
- status
- input
- output
- execution_time

  TaskPlans
- id
- task_id
- plan
- version

  Reports
- id
- task_id
- content
- quality_score

  ResearchSources
- id
- task_id
- url
- title
- extracted_content
  
Use SQLAlchemy and Alembic for database management and migrations.

"""Initial database schema

Revision ID: 001_initial_schema
Revises: 
Create Date: 2024-01-15 10:00:00.000000

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision = '001_initial_schema'
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    """Create initial database schema."""
    
    # Create custom ENUM types
    goal_status = postgresql.ENUM(
        'draft', 'active', 'on_hold', 'completed', 'cancelled',
        name='goal_status'
    )
    goal_status.create(op.get_bind())
    
    task_status = postgresql.ENUM(
        'not_started', 'in_progress', 'blocked', 'completed', 'cancelled',
        name='task_status'
    )
    task_status.create(op.get_bind())
    
    priority_level = postgresql.ENUM(
        'low', 'medium', 'high', 'critical',
        name='priority_level'
    )
    priority_level.create(op.get_bind())
    
    dependency_type = postgresql.ENUM(
        'finish_to_start', 'start_to_start', 'finish_to_finish', 'start_to_finish',
        name='dependency_type'
    )
    dependency_type.create(op.get_bind())
    
    # Create goals table
    op.create_table(
        'goals',
        sa.Column('id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('title', sa.String(length=255), nullable=False),
        sa.Column('description', sa.Text(), nullable=True),
        sa.Column('target_date', sa.DateTime(timezone=True), nullable=True),
        sa.Column('complexity_level', sa.Integer(), nullable=False),
        sa.Column('status', goal_status, nullable=False),
        sa.Column('ai_analysis', postgresql.JSON(astext_type=sa.Text()), nullable=True),
        sa.Column('progress_percentage', sa.Integer(), nullable=False),
        sa.Column('created_at', sa.DateTime(timezone=True), nullable=False),
        sa.Column('updated_at', sa.DateTime(timezone=True), nullable=False),
        sa.CheckConstraint('complexity_level >= 1 AND complexity_level <= 10'),
        sa.PrimaryKeyConstraint('id'),
        sa.Index('ix_goals_id', 'id'),
        sa.Index('ix_goals_status_date', 'status', 'target_date'),
        sa.Index('ix_goals_title', 'title')
    )
    
    # Create tasks table
    op.create_table(
        'tasks',
        sa.Column('id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('goal_id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('title', sa.String(length=255), nullable=False),
        sa.Column('description', sa.Text(), nullable=True),
        sa.Column('estimated_hours', sa.DECIMAL(precision=5, scale=2), nullable=True),
        sa.Column('actual_hours', sa.DECIMAL(precision=5, scale=2), nullable=True),
        sa.Column('start_date', sa.DateTime(timezone=True), nullable=True),
        sa.Column('end_date', sa.DateTime(timezone=True), nullable=True),
        sa.Column('deadline', sa.DateTime(timezone=True), nullable=True),
        sa.Column('priority', priority_level, nullable=False),
        sa.Column('status', task_status, nullable=False),
        sa.Column('completion_percentage', sa.Integer(), nullable=False),
        sa.Column('ai_generated', sa.Boolean(), nullable=False),
        sa.Column('ai_confidence', sa.DECIMAL(precision=3, scale=2), nullable=True),
        sa.Column('created_at', sa.DateTime(timezone=True), nullable=False),
        sa.Column('updated_at', sa.DateTime(timezone=True), nullable=False),
        sa.ForeignKeyConstraint(['goal_id'], ['goals.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id'),
        sa.Index('ix_tasks_deadline', 'deadline'),
        sa.Index('ix_tasks_goal_status', 'goal_id', 'status'),
        sa.Index('ix_tasks_id', 'id'),
        sa.Index('ix_tasks_priority', 'priority'),
        sa.Index('ix_tasks_status', 'status')
    )
    
    # Create task_dependencies table
    op.create_table(
        'task_dependencies',
        sa.Column('id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('predecessor_id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('successor_id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('dependency_type', dependency_type, nullable=False),
        sa.Column('lag_days', sa.Integer(), nullable=False),
        sa.Column('is_critical', sa.Boolean(), nullable=False),
        sa.Column('ai_generated', sa.Boolean(), nullable=False),
        sa.Column('ai_confidence', sa.Integer(), nullable=True),
        sa.ForeignKeyConstraint(['predecessor_id'], ['tasks.id'], ondelete='CASCADE'),
        sa.ForeignKeyConstraint(['successor_id'], ['tasks.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('predecessor_id', 'successor_id', name='uq_task_dependency'),
        sa.Index('ix_task_dependencies_id', 'id'),
        sa.Index('ix_task_dependencies_predecessor_id', 'predecessor_id'),
        sa.Index('ix_task_dependencies_successor_id', 'successor_id')
    )
    
    # Create task_history table for audit trail
    op.create_table(
        'task_history',
        sa.Column('id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('task_id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('field_name', sa.String(length=50), nullable=True),
        sa.Column('old_value', sa.Text(), nullable=True),
        sa.Column('new_value', sa.Text(), nullable=True),
        sa.Column('changed_by', postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column('changed_at', sa.DateTime(timezone=True), nullable=False),
        sa.ForeignKeyConstraint(['task_id'], ['tasks.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id'),
        sa.Index('ix_task_history_id', 'id'),
        sa.Index('ix_task_history_task_id', 'task_id'),
        sa.Index('ix_task_history_changed_at', 'changed_at')
    )
    
    # Create full-text search indexes
    op.execute("""
        CREATE INDEX ix_goals_search ON goals 
        USING gin(to_tsvector('english', title || ' ' || COALESCE(description, '')))
    """)
    
    op.execute("""
        CREATE INDEX ix_tasks_search ON tasks 
        USING gin(to_tsvector('english', title || ' ' || COALESCE(description, '')))
    """)


def downgrade() -> None:
    """Drop all tables and types."""
    
    # Drop full-text search indexes
    op.execute("DROP INDEX IF EXISTS ix_goals_search")
    op.execute("DROP INDEX IF EXISTS ix_tasks_search")
    
    # Drop tables in reverse order
    op.drop_table('task_history')
    op.drop_table('task_dependencies')
    op.drop_table('tasks')
    op.drop_table('goals')
    
    # Drop ENUM types
    op.execute("DROP TYPE IF EXISTS dependency_type")
    op.execute("DROP TYPE IF EXISTS priority_level")
    op.execute("DROP TYPE IF EXISTS task_status")
    op.execute("DROP TYPE IF EXISTS goal_status")
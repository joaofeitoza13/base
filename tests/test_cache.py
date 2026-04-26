from dataclasses import asdict

import pytest
from sqlalchemy import select

from src.models import Todo, User


@pytest.mark.asyncio
async def test_create_todo(session, user: User):
    todo = Todo(
        title='Test Todo Cache',
        description='Test Desc Cache',
        state='draft',
        user_id=user.id,
    )

    session.add(todo)
    await session.commit()

    todo = await session.scalar(select(Todo))

    # get pra pegar do cache se não estiver no cache ele pega do banco e adiciona no cache

    assert asdict(todo) == {
        'description': 'Test Desc',
        'id': 1,
        'state': 'draft',
        'title': 'Test Todo',
        'user_id': 1,
    }

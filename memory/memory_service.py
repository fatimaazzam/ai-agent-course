from sqlalchemy import select
from sqlalchemy.dialects.mysql import insert

from database.database_service import DatabaseService
from database.models import Conversation, ConversationMessage


class MemoryService:

    def __init__(self):
        self._db = DatabaseService()


    async def get_history(self, session_id):
        async with self._db.get_session() as session:
            query = (
                select(ConversationMessage.payload)
                .join(Conversation)
                .where(Conversation.session_id == session_id)
                .order_by(ConversationMessage.id.asc())
            )
            result = await session.scalars(query)
            return result.all()

    async def save_history(self, messages:[], session_id:str):
        async with self._db.get_session() as session:
            async with session.begin():

                statement = (
                    insert(Conversation)
                    .values(session_id=session_id)
                    .on_duplicate_key_update(
                        session_id=Conversation.session_id
                    )
                )
                await session.execute(statement)

                query = select(Conversation.id).where(
                    Conversation.session_id == session_id
                )

                conversation_id = await session.scalar(query)

                # Save messages
                records = [
                    ConversationMessage(
                        conversation_id=conversation_id,
                        payload=message
                    )
                    for message in messages
                ]

                session.add_all(records)


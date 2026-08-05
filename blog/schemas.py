from pydantic import BaseModel, ConfigDict, Field

# Base model containing fields shared by multiple schemas
# This helps avoid repeating the same code.
class PostBase(BaseModel):

    # Post title
    # Must be between 1 and 100 characters.
    title: str = Field(min_length=1, max_length=100)
    content: str = Field(min_length=1)
    author: str = Field(min_length=1, max_length=50)


# Schema used when creating a new post.
# It inherits all fields and validations from PostBase.
# Since no extra fields are needed, we simply use "pass".
class PostCreate(PostBase):
    pass


# Schema returned to the client when a post is fetched.
# We will usually add fields like "id" here because the
# database generates them after the post is created.
class PostResponse(PostBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    date_poster: str
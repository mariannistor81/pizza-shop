CREATE TABLE [auth_user] (
  [id] integer PRIMARY KEY,
  [username] nvarchar(255)
)
GO

CREATE TABLE [category] (
  [id] integer PRIMARY KEY,
  [name] nvarchar(255)
)
GO

CREATE TABLE [pizza] (
  [id] integer PRIMARY KEY,
  [category_id] integer,
  [name] nvarchar(255),
  [description] text,
  [price] decimal,
  [image] nvarchar(255),
  [available] boolean
)
GO

CREATE TABLE [review] (
  [id] integer PRIMARY KEY,
  [pizza_id] integer,
  [user_id] integer,
  [guest_name] nvarchar(255),
  [rating] integer,
  [comment] text,
  [created_at] datetime
)
GO

CREATE TABLE [order] (
  [id] integer PRIMARY KEY,
  [user_id] integer,
  [full_name] nvarchar(255),
  [phone] nvarchar(255),
  [address] nvarchar(255),
  [created_at] datetime,
  [paid] boolean
)
GO

CREATE TABLE [order_item] (
  [id] integer PRIMARY KEY,
  [order_id] integer,
  [pizza_id] integer,
  [price] decimal,
  [quantity] integer
)
GO

CREATE TABLE [post] (
  [id] integer PRIMARY KEY,
  [title] nvarchar(255),
  [slug] nvarchar(255) UNIQUE,
  [content] text,
  [published] boolean,
  [created_at] datetime
)
GO

ALTER TABLE [pizza] ADD FOREIGN KEY ([category_id]) REFERENCES [category] ([id])
GO

ALTER TABLE [review] ADD FOREIGN KEY ([pizza_id]) REFERENCES [pizza] ([id])
GO

ALTER TABLE [review] ADD FOREIGN KEY ([user_id]) REFERENCES [auth_user] ([id])
GO

ALTER TABLE [order] ADD FOREIGN KEY ([user_id]) REFERENCES [auth_user] ([id])
GO

ALTER TABLE [order_item] ADD FOREIGN KEY ([order_id]) REFERENCES [order] ([id])
GO

ALTER TABLE [order_item] ADD FOREIGN KEY ([pizza_id]) REFERENCES [pizza] ([id])
GO

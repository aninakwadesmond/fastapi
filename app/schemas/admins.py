def adminEntity(admin) -> dict: 

  return {key:str(value) if key == "_id" else value  for key, value in admin.items()}



def adminsEntity(admins) -> list:
  return [adminEntity(admin) for admin in admins]
import ldap3
from ldap3.core.exceptions import LDAPException
from app.core.config import settings
from app.schemas.auth import UserInfo

def authenticate(username: str, password: str) -> UserInfo:
    server_address = f"{settings.LDAP_HOST}:{settings.LDAP_PORT}"
    user_dn = f"{username}@{settings.LDAP_DOMAIN}"
    
    try:
        server = ldap3.Server(server_address, get_info=ldap3.ALL)
        conn = ldap3.Connection(server, user=user_dn, password=password, auto_bind=True)
        
        base_dn = "DC=" + settings.LDAP_DOMAIN.replace(".", ",DC=")
        search_filter = f"(sAMAccountName={username})"
        
        conn.search(
            search_base=base_dn,
            search_filter=search_filter,
            attributes=['displayName', 'distinguishedName']
        )
        
        if not conn.entries:
            raise ValueError("User not found after successful bind")
            
        entry = conn.entries[0]
        display_name = str(entry.displayName) if entry.displayName else username
        dn = str(entry.distinguishedName)
        
        ou = ""
        for part in dn.split(','):
            part = part.strip()
            if part.upper().startswith("OU="):
                ou = part[3:]
                break
                
        return UserInfo(
            username=username,
            displayName=display_name,
            ou=ou
        )

    except LDAPException as ldap_error:
        if "invalidCredentials" in str(ldap_error) or "80090308" in str(ldap_error):
            raise ValueError("Invalid credentials")
        raise

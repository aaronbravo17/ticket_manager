export interface User {
    id?: number;
    password?: string;
    last_login?: string | null;
    is_superuser?: boolean;
    first_name?: string;
    last_name?: string;
    date_joined?: string;
    username?: string;
    name?: string;
    email?: string;
    failed_attempts?: number;
    is_active?: boolean;
    is_staff?: boolean;
    groups?: [];
    user_permissions?: [];

}
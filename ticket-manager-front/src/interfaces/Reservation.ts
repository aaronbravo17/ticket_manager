export interface ReservationRead {
    id: number;
    user_obj: {
        id: number;
        password: string;
        last_login: string | null;
        is_superuser: boolean;
        first_name: string;
        last_name: string;
        date_joined: string;
        username: string;
        name: string;
        email: string;
        failed_attempts: number;
        is_active: boolean;
        is_staff: boolean;
        groups: [];
        user_permissions: [];
    };
    destination_obj: {
        id: number;
        name: string;
        code: string;
        created_at: string;
    };
    travel_date: string;
    travel_status: string;
    created_at: Date;
    updated_at: Date;
}

export interface ReservationWrite {
    id?: number;
    user?: number | undefined;
    destination: number;
    travel_date: string;
    travel_status: string;
    created_at?: Date;
    updated_at?: Date;
}
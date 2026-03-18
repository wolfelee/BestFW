import { LogoutButton } from "@/components/shared/logout-button";

interface User {
  full_name: string;
  email: string;
}

interface UserNavProps {
  user: User;
}

export function UserNav({ user }: UserNavProps) {
  return (
    <div className="relative flex items-center gap-3">
      <div className="text-right text-sm">
        <p className="font-medium">{user.full_name}</p>
        <p className="text-muted-foreground">{user.email}</p>
      </div>
      <div className="flex h-9 w-9 items-center justify-center rounded-full bg-primary text-sm font-medium text-primary-foreground">
        {user.full_name.charAt(0).toUpperCase()}
      </div>
      <LogoutButton />
    </div>
  );
}

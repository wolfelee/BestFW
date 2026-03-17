"use client";

interface User {
  full_name: string;
  email: string;
}

interface UserNavProps {
  user: User;
  onLogout: () => void;
}

export function UserNav({ user, onLogout }: UserNavProps) {
  return (
    <div className="relative flex items-center gap-3">
      <div className="text-right text-sm">
        <p className="font-medium">{user.full_name}</p>
        <p className="text-muted-foreground">{user.email}</p>
      </div>
      <div className="flex h-9 w-9 items-center justify-center rounded-full bg-primary text-sm font-medium text-primary-foreground">
        {user.full_name.charAt(0).toUpperCase()}
      </div>
      <button
        onClick={onLogout}
        className="rounded-md px-3 py-1.5 text-sm text-muted-foreground transition-colors hover:bg-accent hover:text-accent-foreground"
      >
        Sign Out
      </button>
    </div>
  );
}

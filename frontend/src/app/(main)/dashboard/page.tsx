import { requireCurrentUser } from "@/lib/server-auth";

export default async function DashboardPage() {
  const user = await requireCurrentUser();

  return (
    <div className="space-y-6 py-6">
      <div>
        <h2 className="text-2xl font-bold tracking-tight">Dashboard</h2>
        <p className="text-muted-foreground">
          Welcome back, {user?.full_name}
        </p>
      </div>

      <div className="grid gap-4 md:grid-cols-3">
        <div className="rounded-lg border bg-card p-6">
          <h3 className="text-sm font-medium text-muted-foreground">Email</h3>
          <p className="mt-1 text-lg font-semibold">{user?.email}</p>
        </div>
        <div className="rounded-lg border bg-card p-6">
          <h3 className="text-sm font-medium text-muted-foreground">Status</h3>
          <p className="mt-1 text-lg font-semibold">
            {user?.is_active ? "Active" : "Inactive"}
          </p>
        </div>
        <div className="rounded-lg border bg-card p-6">
          <h3 className="text-sm font-medium text-muted-foreground">Role</h3>
          <p className="mt-1 text-lg font-semibold">
            {user?.is_superuser ? "Admin" : "User"}
          </p>
        </div>
      </div>
    </div>
  );
}

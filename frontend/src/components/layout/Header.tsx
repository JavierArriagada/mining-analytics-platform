import { useAuthStore } from '@/stores/auth.store';

export function Header() {
  const user = useAuthStore((state) => state.user);

  return (
    <header className="fixed left-64 right-0 top-0 z-30 flex h-16 items-center justify-between border-b bg-white px-6 shadow-sm">
      <h2 className="text-lg font-semibold text-gray-800">
        Mining Analytics Platform
      </h2>
      <div className="flex items-center gap-4">
        <div className="text-right">
          <p className="text-sm font-medium text-gray-900">{user?.username}</p>
          <p className="text-xs text-gray-500 capitalize">{user?.role}</p>
        </div>
        <div className="h-8 w-8 rounded-full bg-primary/10 flex items-center justify-center text-primary font-bold">
          {user?.username?.charAt(0).toUpperCase()}
        </div>
      </div>
    </header>
  );
}

import { useUser, useClerk } from "@clerk/clerk-react";
import Layout from "../components/Layout";
import { Card, Button } from "../components/UI";

export default function Settings() {
  const { user } = useUser();
  const { signOut } = useClerk();
  return (
    <Layout>
      <h1 className="text-2xl font-bold mb-6">Account Settings</h1>
      <Card className="max-w-md space-y-4">
        <div><p className="text-slate-400 text-xs">Email</p><p>{user?.primaryEmailAddress?.emailAddress}</p></div>
        <div><p className="text-slate-400 text-xs">Plan</p><p>Free — 5 reviews/month</p></div>
        <Button variant="danger" onClick={() => signOut()}>Log out</Button>
      </Card>
    </Layout>
  );
}
import { AppShell } from "@/components/app-shell";
import { ModulePage } from "@/components/module-page";
import { getModuleData } from "@/lib/api";

export default async function Page() {
  const data = await getModuleData("security", "security-settings");
  return <AppShell><ModulePage data={data} /></AppShell>;
}

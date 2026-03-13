export type StatusTone = "neutral" | "success" | "warning" | "danger";

export interface NavItem {
  href: string;
  label: string;
}

export interface PanelCard {
  title: string;
  value?: string;
  description?: string;
  tone?: StatusTone;
  items?: string[];
}

export interface ModulePageData {
  title: string;
  subtitle: string;
  heroStat: string;
  heroLabel: string;
  confidenceLabel?: string;
  reviewState?: string;
  panels: PanelCard[];
}

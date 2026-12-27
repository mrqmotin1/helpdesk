// Hook `helpdesk_brand` (helpdesk/www/helpdesk/index.py get_brand): the hosting app's name, icon and help link.
type Brand = {
  title?: string;
  logo?: string;
  favicon?: string;
  desk_logo?: string;
  help_url?: string;
  hide_docs?: number;
};

export function hostBrand(): Brand {
  return (window as any).helpdesk_brand || {};
}

/** The hosting app gives its own help instead of the upstream documentation and tours. */
export function hidesDocs(): boolean {
  return Boolean(hostBrand().hide_docs);
}

/** A documentation link; with `hide_docs` it opens the hosting app's own help. */
export function docsLink(url: string): string {
  const { help_url } = hostBrand();
  return hidesDocs() && help_url ? help_url : url;
}

export function openHelp(url = "https://docs.frappe.io/helpdesk") {
  window.open(docsLink(url), "_blank", "noopener");
}

// Reviewed reading help only. Never infer a finding from a word in a report.
export const WORD_DEFINITIONS = Object.freeze([
  ['ip', 'IP address', ['IP addresses', 'IP address', 'IP'], 'An address used to reach a device on this network. It can change or be reused, so an address alone does not prove which device it is.'],
  ['ipv4', 'IPv4', ['IPv4'], 'A type of network address written as four numbers, such as 192.168.1.10. NetGuard checks only the authorised private IPv4 range.'],
  ['cidr', 'CIDR', ['CIDR'], 'A way to write a network range, such as 192.168.1.0/24. The number after the slash describes the size of the range; /24 contains 256 addresses.'],
  ['network-range', 'Network range', ['network range', 'subnet'], 'The group of addresses that the app is allowed to check. It limits the scan to part of a private network.'],
  ['adapter', 'Network adapter', ['network adapter', 'network interface'], 'The connection this computer uses to reach a network, such as Wi-Fi or Ethernet. Choosing a different one can change which network is reachable.'],
  ['mac', 'MAC address', ['MAC addresses', 'MAC address'], 'A local network identifier reported for a connection. It may be hidden, changed or copied, so it is a clue rather than proof of device identity.'],
  ['hostname', 'Hostname', ['hostnames', 'hostname'], 'A name reported for a device. Different sources may disagree, and a reported name is not a verified identity.'],
  ['port', 'Port', ['open ports', 'open port', 'ports', 'port'], 'A numbered connection point for a device feature. An open port answered a check; that alone does not mean the device is unsafe or reachable from the internet.'],
  ['tcp', 'TCP', ['TCP'], 'A way devices exchange information that sets up a connection and checks delivery. NetGuard tests selected connection points; a reply is not itself a security problem.'],
  ['udp', 'UDP', ['UDP'], 'A way devices send messages without first setting up a connection. A missing reply can have several causes and does not prove that a feature is closed or safe.'],
  ['service', 'Service', ['services', 'service'], 'A feature a device offers over the network, such as a web page or file sharing. Detecting it does not show who uses it or whether it is vulnerable.'],
  ['fingerprint', 'Software fingerprint', ['software fingerprints', 'software fingerprint'], 'Clues in a reply that suggest a software product and version. These clues may be incomplete or misleading; they are not a verified device software inventory.'],
  ['cve', 'CVE', ['CVEs', 'CVE'], 'A reference number for a publicly reported software vulnerability. A possible match is research to review, not confirmation that the problem affects this device.'],
  ['nvd', 'NVD', ['NVD'], 'The National Vulnerability Database: a public source of software vulnerability records. An optional lookup sends software details to that service; the results still need review.'],
  ['cpe', 'CPE', ['CPE'], 'A standard label for a software product and sometimes its version. The app can use it to research published problems; a matching label does not confirm a vulnerable device.'],
  ['vulnerability', 'Vulnerability', ['vulnerabilities', 'vulnerability'], 'A weakness that could be used to cause harm. A scan observation or database reference alone may not establish that the weakness is present or usable here.'],
  ['severity', 'Severity', ['severity', 'risk level'], 'How serious a recorded issue could be if it applies. This differs from evidence strength, which describes how well the recorded facts support it.'],
  ['confidence', 'Evidence strength', ['evidence strength', 'confidence'], 'How strongly the recorded facts support an observation. It is not a safety score, a guarantee, or a measured probability that a device is secure.'],
  ['http', 'HTTP', ['HTTP'], 'A way to access a web page without protecting the information in transit. A response does not prove that a login page or sensitive information was present.'],
  ['https', 'HTTPS', ['HTTPS'], 'A way to access a web page over a protected connection. Protection depends on the connection and certificate; it does not prove that the whole device is safe.'],
  ['tls', 'TLS / SSL', ['TLS', 'SSL'], 'Technologies used to protect a connection. SSL is an older name often seen in technical output. The exact version and configuration matter when assessing protection.'],
  ['certificate', 'Certificate', ['certificates', 'certificate'], 'Information a service presents to help establish its identity and protect a connection. A certificate reply alone does not prove that every connection or device feature is protected.'],
  ['encryption', 'Encryption', ['encryption', 'encrypted'], 'Protection that scrambles information so it cannot be read without the right key. Its presence on one connection does not establish protection for every device feature.'],
  ['ssh', 'SSH', ['SSH'], 'A way to sign in to or manage a device over a protected connection. Finding it does not mean someone has signed in or that its settings are secure.'],
  ['telnet', 'Telnet', ['Telnet'], 'An older way to manage a device that does not protect login details in transit. A reply identifies a feature to review; this scan does not attempt to log in.'],
  ['ftp', 'FTP', ['FTP'], 'A file-transfer feature. Basic FTP does not protect information in transit; the recorded checks do not establish whether a protected alternative is available.'],
  ['smb', 'SMB', ['SMB'], 'A feature commonly used for Windows file and printer sharing. Its presence can be normal; the version and settings determine what protection is available.'],
  ['rdp', 'RDP', ['RDP'], 'A feature used to view and control a computer remotely. A response does not establish that anyone has connected or that it is accessible from the internet.'],
  ['vnc', 'VNC', ['VNC'], 'A feature for viewing or controlling a device screen remotely. Detecting it does not show who can use it or whether its access is protected.'],
  ['dns', 'DNS', ['DNS'], 'A system that translates names into network addresses. A device may offer this as a normal network function; the recorded check has a limited scope.'],
  ['mdns', 'mDNS', ['mDNS'], 'Local device announcements that can advertise a name or feature without a central directory. They are unverified claims, not proof that a service answered a scan.'],
  ['upnp', 'UPnP', ['UPnP'], 'A way devices advertise features and offer local management information. A description does not prove that a router has opened internet access to the device.'],
  ['snmp', 'SNMP', ['SNMP'], 'A feature for reading or managing network device information. What can be accessed depends on its version, permissions and configuration.'],
  ['ntp', 'NTP', ['NTP'], 'A feature devices use to keep their clocks in step. Detecting a time service alone is not evidence of a security problem.'],
  ['mqtt', 'MQTT', ['MQTT'], 'A messaging system often used by smart-home devices. A response does not establish who may connect or whether messages are protected.'],
  ['rtsp', 'RTSP', ['RTSP'], 'A way to control media streams, often used by cameras. A response does not mean the scan viewed a stream or gained access to the camera.'],
  ['netbios', 'NetBIOS', ['NetBIOS'], 'An older set of local networking features that may report computer names or support sharing. Reported information is a clue, not verified identity.'],
  ['dhcp', 'DHCP', ['DHCP'], 'A feature that gives devices network addresses for a period of time. An address lease can help identify a device but may become outdated.'],
  ['xml', 'XML', ['XML'], 'The structured format Nmap uses to return scan details. NetGuard reads these details to build a saved report; retained raw output can include private network information.'],
  ['json', 'JSON', ['JSON'], 'A structured text format used for saved reports and settings. It stores recorded facts and related data so the app can reopen them later.'],
  ['nmap', 'Nmap', ['Nmap'], 'The local tool that sends the authorised network checks. NetGuard turns its recorded replies into observations and explanations; it does not test every possible weakness.'],
  ['ollama', 'Ollama', ['Ollama'], 'The local program that runs the language model used to prepare explanations. It works from saved findings rather than deciding which network checks to run.'],
  ['ai', 'AI', ['AI'], 'Software used here to help prepare readable explanations from recorded findings. Its wording is checked; if preparation fails, the app keeps the saved facts and reviewed fallback guidance.'],
  ['fallback', 'Fallback guidance', ['fallback guidance', 'fallback'], 'Reviewed explanation text used when local model wording cannot be accepted or prepared. The recorded scan facts remain available.'],
  ['light', 'Light scan', ['Light scan'], 'A shorter profile that checks 12 TCP and 3 UDP ports on discovered or selected devices. It cannot check every possible feature or establish that a device is safe.'],
  ['deep', 'Deep scan', ['Deep scan'], 'A more detailed profile for one selected device: all 65,535 TCP ports and 25 selected UDP ports. It can take longer and still cannot establish that a device is safe.'],
  ['queue', 'Queued', ['queue', 'queued'], 'Waiting for a scanning or explanation slot. Accepted work can wait because the app limits how many tasks run at the same time.'],
  ['timeout', 'Timeout', ['timed out', 'timeout'], 'A check or task reached its time limit. The result is incomplete; it must not be read as a passed check or proof that the feature is absent.'],
  ['filtered', 'Filtered port', ['filtered ports', 'filtered port', 'open|filtered'], 'The scanner could not determine the port state from the replies. Filtering or a missing response may be involved; an open|filtered result does not confirm an open service.'],
  ['provenance', 'Provenance', ['provenance'], 'The recorded source and history of a piece of information, such as which scan or model produced it. This helps you distinguish observations, later notes and generated wording.'],
].map(([key, title, aliases, description]) => Object.freeze({ key, title, aliases: Object.freeze(aliases), description })));

const byAlias = new Map(WORD_DEFINITIONS.flatMap(term => term.aliases.map(alias => [alias.toLowerCase(), term])));
const escaped = [...byAlias.keys()].sort((a, b) => b.length - a.length)
  .map(alias => alias.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'));
const pattern = new RegExp(`(?<![\\p{L}\\p{N}_.:/-])(?:${escaped.join('|')})(?![\\p{L}\\p{N}_./-]|://)`, 'giu');

// Keep the exact original text, including case, spacing and unrecognised words.
export function explainableWords(value) {
  if (typeof value !== 'string') return [];
  return [...value.matchAll(pattern)].map(match => ({ index: match.index, text: match[0], term: byAlias.get(match[0].toLowerCase()) }));
}

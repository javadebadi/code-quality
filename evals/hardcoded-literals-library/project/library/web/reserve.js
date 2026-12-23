export function reserveButton(member) {
  if (member.reservations.length >= 5) {
    return { enabled: false, hint: "You can reserve 5 books at a time" };
  }
  return { enabled: true, hint: "" };
}

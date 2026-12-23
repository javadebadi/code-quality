const BOOKS_IN_A_ROW = 4;

export function rows(books) {
  const result = [];
  for (let i = 0; i < books.length; i += BOOKS_IN_A_ROW) {
    result.push(books.slice(i, i + BOOKS_IN_A_ROW));
  }
  return result;
}

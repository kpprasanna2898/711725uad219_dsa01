def flood_fill(image, sr, sc, color):

    old = image[sr][sc]

    if old == color:
        return image

    def fill(r, c):

        if r < 0 or r >= len(image) or c < 0 or c >= len(image[r]):
            return

        if image[r][c] != old:
            return

        image[r][c] = color

        fill(r + 1, c)  # Down
        fill(r - 1, c)  # Up
        fill(r, c + 1)  # Right
        fill(r, c - 1)  # Left

    fill(sr, sc)

    return image


print(flood_fill([[1, 1, 1], [1, 1, 0], [1, 0, 1]], 1, 1, 2))

print(flood_fill([[0, 0, 0], [0, 0, 0]], 0, 0, 0))

# Suppose you'll give this square of strange words and you must find an specific word in that
# like a programming language like 'rust', 'java' or 'ruby' or any word you want:
"""
'jefblpepre'
'camdcimgtc'
'oivokprjsm'
'pbwasqroua'
'rixilelhrs'
'wolcqlirpc'
'screeaumgr'
'alxhpburyi'
'jalaycalmp'
'clojurermt'
"""


def search(puzzle: list, word: str):
    # reverse the word list
    # puzzle.reverse()

    puzzle_word_length = len(puzzle[0])

    def top_to_bottom_locate(word):

        for column in range(puzzle_word_length):
            sample_vertical_string = "".join([element[column] for element in puzzle])

            if word in sample_vertical_string:
                # Returning the first element and last element
                first_letter_column_axis = last_letter_column_axis = column
                first_letter_row_axis = sample_vertical_string.find(word)
                last_letter_row_axis = sample_vertical_string.find(word) + len(word) - 1

                first_point = tuple((first_letter_row_axis, first_letter_column_axis))
                second_point = tuple((last_letter_row_axis, last_letter_column_axis))

                return (first_point, second_point)

    def bottom_to_top_locate(word):

        for column in range(puzzle_word_length):
            sample_vertical_string = "".join([element[column] for element in puzzle])

            sample_reversed_vertical_string = sample_vertical_string[::-1]

            if word in sample_reversed_vertical_string:
                # Returning the first element and last element
                first_letter_column_axis = last_letter_column_axis = column
                first_letter_row_axis = (
                    len(sample_vertical_string)
                    - sample_reversed_vertical_string.find(word)
                    - 1
                )

                last_letter_row_axis = len(sample_vertical_string) - (
                    sample_reversed_vertical_string.find(word) + len(word)
                )

                first_point = tuple((first_letter_row_axis, first_letter_column_axis))
                second_point = tuple((last_letter_row_axis, last_letter_column_axis))

                return (first_point, second_point)

    def left_to_right_locate(word: str):

        for element in puzzle:
            sample_horizontal_string = element

            if word in sample_horizontal_string:
                # first and last character value
                index = sample_horizontal_string.find(word)
                first_letter_column_axis = index
                last_letter_column_axis = index + len(word) - 1

                # the row value is constant and equal in each character of 'word'
                first_letter_row_axis = last_letter_row_axis = puzzle.index(element)

                # returning the first element and last element
                first_point = tuple((first_letter_row_axis, first_letter_column_axis))
                second_point = tuple((last_letter_row_axis, last_letter_column_axis))

                return (first_point, second_point)

    def right_to_left_locate(word: str):

        for element in puzzle:
            sample_reversed_horizontal_string = element[::-1]

            if word in sample_reversed_horizontal_string:
                # first and last character value
                index = sample_reversed_horizontal_string.find(word)
                first_letter_column_axis = (
                    len(sample_reversed_horizontal_string) - index - 1
                )
                last_letter_column_axis = len(sample_reversed_horizontal_string) - (
                    index + len(word)
                )

                # the row value is constant and equal in each character of 'word'
                first_letter_row_axis = last_letter_row_axis = puzzle.index(element)

                # returning the first element and last element
                first_point = tuple((first_letter_row_axis, first_letter_column_axis))
                second_point = tuple((last_letter_row_axis, last_letter_column_axis))

                return (first_point, second_point)

    def bottom_left_to_top_right(word: str):

        # defining moving vector
        dx, dy = 1, 1

        for column in range(puzzle_word_length):
            sample_string_diagonal_one = ""
            row_init = 0
            column_init = column

            for move_level in range(puzzle_word_length - column):
                row = row_init + move_level * dx
                col = column_init + move_level * dy
                sample_string_diagonal_one += puzzle[row][col]

            if word in sample_string_diagonal_one:
                # first and last character value
                index = sample_string_diagonal_one.find(word)

                first_letter_column_axis = column_init + index * dy
                first_letter_row_axis = row_init + index * dx

                last_letter_column_axis = first_letter_column_axis + len(word) - 1
                last_letter_row_axis = first_letter_row_axis + len(word) - 1

                # returning the first element and last element
                first_point = tuple((first_letter_row_axis, first_letter_column_axis))
                second_point = tuple((last_letter_row_axis, last_letter_column_axis))

                return (first_point, second_point)

        for row in range(len(puzzle)):
            sample_string_diagonal_one = ""
            row_init = row
            column_init = 0

            for move_level in range(len(puzzle) - row):
                puz_row = row_init + move_level * dx
                col = column_init + move_level * dy
                sample_string_diagonal_one += puzzle[puz_row][col]

            if word in sample_string_diagonal_one:
                # first and last character value
                index = sample_string_diagonal_one.find(word)

                first_letter_column_axis = column_init + index * dy
                first_letter_row_axis = row_init + index * dx

                last_letter_column_axis = first_letter_column_axis + len(word) - 1
                last_letter_row_axis = first_letter_row_axis + len(word) - 1

                # returning the first element and last element
                first_point = tuple((first_letter_row_axis, first_letter_column_axis))
                second_point = tuple((last_letter_row_axis, last_letter_column_axis))

                return (first_point, second_point)

    def bottom_left_to_top_right_reversed(word: str):

        # defining moving vector
        dx, dy = 1, 1

        for column in range(puzzle_word_length):
            sample_string_diagonal_one = ""
            sample_reversed_string_diagonal_one = ""
            row_init = 0
            column_init = column

            for move_level in range(puzzle_word_length - column):
                row = row_init + move_level * dx
                col = column_init + move_level * dy
                sample_string_diagonal_one += puzzle[row][col]

            sample_reversed_string_diagonal_one = sample_string_diagonal_one[::-1]

            if word in sample_reversed_string_diagonal_one:
                # first and last character value
                index = sample_reversed_string_diagonal_one.find(word)

                origin_index = len(sample_reversed_string_diagonal_one) - index - 1
                first_letter_column_axis = column_init + origin_index * dy
                first_letter_row_axis = row_init + origin_index * dx

                last_letter_column_axis = first_letter_column_axis - (len(word) - 1)
                last_letter_row_axis = first_letter_row_axis - (len(word) - 1)

                # returning the first element and last element
                first_point = tuple((first_letter_row_axis, first_letter_column_axis))
                second_point = tuple((last_letter_row_axis, last_letter_column_axis))

                return (first_point, second_point)

        for row in range(len(puzzle)):
            sample_string_diagonal_one = ""
            sample_reversed_string_diagonal_one = ""
            row_init = row
            column_init = 0

            for move_level in range(len(puzzle) - row):
                puz_row = row_init + move_level * dx
                col = column_init + move_level * dy
                sample_string_diagonal_one += puzzle[puz_row][col]

            sample_reversed_string_diagonal_one = sample_string_diagonal_one[::-1]

            if word in sample_reversed_string_diagonal_one:
                # first and last character value
                index = sample_reversed_string_diagonal_one.find(word)

                origin_index = len(sample_reversed_string_diagonal_one) - index - 1
                first_letter_column_axis = column_init + origin_index * dy
                first_letter_row_axis = row_init + origin_index * dx

                last_letter_column_axis = first_letter_column_axis - (len(word) - 1)
                last_letter_row_axis = first_letter_row_axis - (len(word) - 1)

                # returning the first element and last element
                first_point = tuple((first_letter_row_axis, first_letter_column_axis))
                second_point = tuple((last_letter_row_axis, last_letter_column_axis))

                return (first_point, second_point)

    def top_left_to_bottom_right(word: str):

        # defining moving vector
        dx, dy = -1, 1

        for column in range(puzzle_word_length):
            sample_string_diagonal_slope_negative_one = ""
            row_init = len(puzzle) - 1
            column_init = column

            for move_level in range(puzzle_word_length - column):
                row = row_init + move_level * dx
                col = column_init + move_level * dy
                sample_string_diagonal_slope_negative_one += puzzle[row][col]

            if word in sample_string_diagonal_slope_negative_one:
                # first and last character value
                index = sample_string_diagonal_slope_negative_one.find(word)

                first_letter_column_axis = column_init + index * dy
                first_letter_row_axis = row_init + index * dx

                last_letter_column_axis = first_letter_column_axis + (len(word) - 1)
                last_letter_row_axis = first_letter_row_axis - (len(word) - 1)

                # returning the first element and last element
                first_point = tuple((first_letter_row_axis, first_letter_column_axis))
                second_point = tuple((last_letter_row_axis, last_letter_column_axis))

                return (first_point, second_point)

        for row in range(len(puzzle)):
            sample_string_diagonal_slope_negative_one = ""
            row_init = len(puzzle) - row - 1
            column_init = 0

            for move_level in range(len(puzzle) - row):
                puz_row = row_init + move_level * dx
                col = column_init + move_level * dy
                sample_string_diagonal_slope_negative_one += puzzle[puz_row][col]

            if word in sample_string_diagonal_slope_negative_one:
                # first and last character value
                index = sample_string_diagonal_slope_negative_one.find(word)

                first_letter_column_axis = column_init + index * dy
                first_letter_row_axis = row_init + index * dx

                last_letter_column_axis = first_letter_column_axis + (len(word) - 1)
                last_letter_row_axis = first_letter_row_axis - (len(word) - 1)

                # returning the first element and last element
                first_point = tuple((first_letter_row_axis, first_letter_column_axis))
                second_point = tuple((last_letter_row_axis, last_letter_column_axis))

                return (first_point, second_point)

    def top_left_to_bottom_right_reversed(word: str):

        # defining moving vector
        dx, dy = -1, 1

        # finding in beneath of main diagonal
        for column in range(puzzle_word_length):
            sample_string_diagonal_slope_negative_one = ""
            row_init = len(puzzle) - 1
            column_init = column

            for move_level in range(puzzle_word_length - column):
                row = row_init + move_level * dx
                col = column_init + move_level * dy
                sample_string_diagonal_slope_negative_one += puzzle[row][col]

            sample_reversed = sample_string_diagonal_slope_negative_one[::-1]

            if word in sample_reversed:
                index = sample_reversed.find(word)
                origin_index = (
                    len(sample_string_diagonal_slope_negative_one) - index - 1
                )

                first_letter_column_axis = column_init + origin_index * dy
                first_letter_row_axis = row_init + origin_index * dx

                last_letter_column_axis = first_letter_column_axis - (len(word) - 1)
                last_letter_row_axis = first_letter_row_axis + (len(word) - 1)

                # returning the first element and last element
                first_point = tuple((first_letter_row_axis, first_letter_column_axis))
                second_point = tuple((last_letter_row_axis, last_letter_column_axis))

                return (first_point, second_point)

        # finding in top of main diagonal
        for row in range(len(puzzle)):
            sample_string_diagonal_slope_negative_one = ""
            row_init = len(puzzle) - row - 1
            column_init = 0

            for move_level in range(len(puzzle) - row):
                puz_row = row_init + move_level * dx
                col = column_init + move_level * dy
                sample_string_diagonal_slope_negative_one += puzzle[puz_row][col]

            sample_reversed = sample_string_diagonal_slope_negative_one[::-1]

            if word in sample_reversed:
                index = sample_reversed.find(word)
                origin_index = (
                    len(sample_string_diagonal_slope_negative_one) - index - 1
                )

                first_letter_column_axis = column_init + origin_index * dy
                first_letter_row_axis = row_init + origin_index * dx

                last_letter_column_axis = first_letter_column_axis - (len(word) - 1)
                last_letter_row_axis = first_letter_row_axis + (len(word) - 1)

                # returning the first element and last element
                first_point = tuple((first_letter_row_axis, first_letter_column_axis))
                second_point = tuple((last_letter_row_axis, last_letter_column_axis))

                return (first_point, second_point)

    # executing all functions
    result1 = top_to_bottom_locate(word)
    result2 = bottom_to_top_locate(word)
    result3 = left_to_right_locate(word)
    result4 = right_to_left_locate(word)
    result5 = bottom_left_to_top_right(word)
    result6 = bottom_left_to_top_right_reversed(word)
    result7 = top_left_to_bottom_right(word)
    result8 = top_left_to_bottom_right_reversed(word)

    if result1:
        return result1
    elif result2:
        return result2
    elif result3:
        return result3
    elif result4:
        return result4
    elif result5:
        return result5
    elif result6:
        return result6
    elif result7:
        return result7
    elif result8:
        return result8
    else:
        return None

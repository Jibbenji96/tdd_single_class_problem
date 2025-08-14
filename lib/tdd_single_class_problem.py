class GrammarStats:
    def __init__(self):
        pass
        self.texts_passed_check = 0
        self.texts_failed_check = 0

    def check(self, text):
        if text == "":
            raise Exception("No text inputted.")
        
        if text[0].istitle() and text[-1] in "!.?":
            self.texts_passed_check += 1
            return True
        else:
            self.texts_failed_check += 1
            return False

    def percentage_good(self):
        print(round((self.texts_passed_check / (self.texts_failed_check + self.texts_passed_check)) * 100))
        return round((self.texts_passed_check / (self.texts_failed_check + self.texts_passed_check)) * 100)

        # Returns:
        #   int: the percentage of texts checked so far that passed the check
        #        defined in the `check` method. The number 55 represents 55%.
        pass

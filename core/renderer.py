
class Colors:
    BLACK = '\033[30m'
    DARK_GRAY = '\033[90m'
    LIGHTER_GRAY = '\033[37m'
    WHITE = '\033[97m'
    ENDC = '\033[0m'



class Renderer:


    def render(self, ascii_frame):
        
        out = []

        for row in ascii_frame: 
            line = []

            for char, contrast in row:
                color = self.get_color(contrast)
                line.append(f"{color}{char}{Colors.ENDC}")

            out.append(''.join(line))

        print("\033[H" + '\n'.join(out), end="", flush=True)



    def hide_cursor(self):
        print("\033[?25l", end="")

    def get_color(self, contrast):
        
        if contrast == 255:
            return Colors.WHITE
        elif 128 <= contrast < 255:
            return Colors.LIGHTER_GRAY
        elif 64 <= contrast < 128:
            return Colors.DARK_GRAY
        else:
            return Colors.BLACK

import yaml

class OutputManager:

    def updateOutput(self):
        with open("./data/data.yaml", "r") as r:
            data = yaml.safe_load(r)

        with open("./data/workEnv.sh", "w") as w:
            i = 0
            for datum in data:
                path = datum["path"].replace("~", "$HOME")

                if i == 0:
                    w.write(
                        f'tmux new-session -d -s workEnv -n {datum["name"]} '
                        f'bash -c "cd {path} && exec bash"\n'
                    )
                else:
                    w.write(
                        f'tmux new-window -t workEnv:{i} -n {datum["name"]} '
                        f'bash -c "cd {path} && exec bash"\n'
                    )
                i += 1

            w.write("tmux attach -t workEnv\n")

        print("Successfully updated the work environment")

class FileSystemNode:
    def __init__(self, name, type="file"):
        self.name = name
        self.type = type  # "file" or "folder"
        self.children = {}  # Dictionary to store child nodes (for folders)
        self.parent = None  # Pointer to the parent node

    def __repr__(self):
        return f"{self.name} ({self.type})"


class FileSystem:
    def __init__(self):
        self.root = FileSystemNode("/")  # Root directory

    def create_node(self, path, type="file"):
        """Creates a file or folder at the given path."""
        parts = path.split("/")
        current_node = self.root
        for i, part in enumerate(parts):
            if not part:
                continue  # Skip empty parts (e.g., "//")
            if i == len(parts) - 1:
                new_node = FileSystemNode(part, type)
                if type == "folder":
                    current_node.children[part] = new_node
                    new_node.parent = current_node
                else:
                    current_node.children[part] = new_node
                    new_node.parent = current_node
                return
            if part not in current_node.children and type != "folder":
                print(f"Error: Cannot create {path}.  Path doesn't exist")
                return
            if part not in current_node.children and type == "folder":
                print(f"Error: Cannot create folder {path}.  Path doesn't exist")
                return
            current_node = current_node.children[part]
        print(f"Error: Cannot create {path}.  Invalid path")


    def delete_node(self, path):
        """Deletes a file or folder at the given path."""
        parts = path.split("/")
        current_node = self.root
        for i, part in enumerate(parts):
            if not part:
                continue
            if i == len(parts) - 1:
                if parts[-1] in current_node.children:
                    del current_node.children[parts[-1]]
                    return
                else:
                    print(f"Error: {path} does not exist.")
                    return
            if part not in current_node.children:
                print(f"Error: {path} does not exist.")
                return
            current_node = current_node.children[part]
        print(f"Error: {path} does not exist.")



    def move_node(self, source_path, destination_path):
        """Moves a file or folder from source_path to destination_path"""
        source_parts = source_path.split("/")
        dest_parts = destination_path.split("/")

        # Get the source node
        source_node = self.find_node(source_path)
        if not source_node:
            print(f"Error: {source_path} not found.")
            return

        # Get the destination node
        dest_node = self.find_node(destination_path)
        if not dest_node:
            print(f"Error: {destination_path} not found.")
            return


        # Check if the destination node is a folder
        if dest_parts and dest_parts[0] == "" and dest_parts[0] != "":
            dest_node = self.root
            for part in dest_parts:
                if part not in dest_node.children:
                    print(f"Error: Cannot move {source_path} to {destination_path}.  Path doesn't exist")
                    return
                dest_node = dest_node.children[part]


        # Rename the source node
        old_name = source_node.name
        source_node.name = dest_parts[-1]  # Rename the node

        # Move the node to the destination
        if dest_parts and dest_parts[0] == "" and dest_parts[0] != "":
            dest_node = self.root
            for part in dest_parts:
                if part not in dest_node.children:
                    print(f"Error: Cannot move {source_path} to {destination_path}.  Path doesn't exist")
                    return
                dest_node = dest_node.children[part]
            dest_node.children[dest_node.name] = dest_node  # Move the node to the destination
            dest_node.parent = dest_node  # Update the parent pointer
        else:
             # Directly move the node if destination is the root
             self.root.children[source_node.name] = source_node
             source_node.parent = self.root


    def display(self, node=None, indent=0):
        """Displays the file system tree structure."""
        if node is None:
            node = self.root
        print("  " * indent + str(node))
        if node.type == "folder":
            for child in node.children.values():
                self.display(child, indent + 1)

    def find_node(self, path):
        """Helper function to find a node by its path"""
        current_node = self.root
        parts = path.split("/")
        for part in parts:
            if not part:
                continue
            if part in current_node.children:
                current_node = current_node.children[part]
            else:
                return None  # Node not found
        return current_node


# Example Usage
if __name__ == "__main__":
    fs = FileSystem()

    while True:
        command = input("Enter command (create/delete/move/display/exit): ").lower()

        if command == "5":
            break

        elif command == "1":
            path = input("Enter path: ")
            fs.create_node(path)

        elif command == "2":
            path = input("Enter path: ")
            fs.delete_node(path)

        elif command == "3":
            source_path = input("Enter source path: ")
            destination_path = input("Enter destination path: ")
            fs.move_node(source_path, destination_path)

        elif command == "4":
            fs.display()

        else:
            print("Invalid command.")

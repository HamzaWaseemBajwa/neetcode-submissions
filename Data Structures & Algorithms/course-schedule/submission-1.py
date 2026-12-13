class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        """Check dependencies recursively; deep chains may hit Python's recursion limit."""
        graph = {course: [] for course in range(numCourses)}
        for course, prerequisite in prerequisites:
            graph[course].append(prerequisite)

        unvisited, exploring, explored = 0, 1, 2
        state = [unvisited] * numCourses

        def isSafe(course: int) -> bool:
            if state[course] == exploring:
                # Returning to a course on the active path closes a cycle.
                return False
            if state[course] == explored:
                return True

            state[course] = exploring
            for prerequisite in graph[course]:
                # This call pauses the current course until its dependency returns.
                if not isSafe(prerequisite):
                    return False

            # Only finish this course after every prerequisite succeeds.
            state[course] = explored
            return True

        for course in range(numCourses):
            if not isSafe(course):
                return False
        return True
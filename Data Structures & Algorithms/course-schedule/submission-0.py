class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # Edges point from each course to the courses it depends on.
        graph = {course: [] for course in range(numCourses)}
        for course, prerequisite in prerequisites:
            graph[course].append(prerequisite)

        unvisited, exploring, explored = 0, 1, 2
        state = [unvisited] * numCourses

        # Start from every component, including disconnected courses.
        for course in range(numCourses):
            if state[course] == explored:
                continue

            # False means enter the course; True means finish it.
            stack = [(course, False)]
            while stack:
                current, finishing = stack.pop()
                if finishing:
                    state[current] = explored
                    continue
                if state[current] == explored:
                    continue
                if state[current] == exploring:
                    # This course is already on the active DFS path: a cycle.
                    return False

                state[current] = exploring
                # LIFO order ensures prerequisites finish before this course.
                stack.append((current, True))
                for prerequisite in graph[current]:
                    stack.append((prerequisite, False))

        return True
class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        x_t, y_t, z_t = target
        curr_x, curr_y, curr_z = -1, -1, -1

        for trip in triplets:
            x, y, z = trip

            # # Check: ignore if any is above target
            # if x > x_t or y > y_t or y > y_t:
            #     continue

            # # Check 2: ignore if all are below target
            # if x < x_t and y < y_t and y < y_t:
            #     continue

            if x <= x_t and y <= y_t and z <= z_t:
                curr_x = max(curr_x, x)
                curr_y = max(curr_y, y)
                curr_z = max(curr_z, z)
        
        return [curr_x, curr_y, curr_z] == target
                


            




        
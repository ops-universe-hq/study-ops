class Solution {
    static String findDay(int day, int month, int year) {
        return java.time.LocalDate.of(year,month,day).getDayOfWeek().name();
    }
}

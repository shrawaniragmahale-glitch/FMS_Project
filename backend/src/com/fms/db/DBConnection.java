package com.fms.db;

import java.sql.Connection;
import java.sql.DriverManager;

public class DBConnection {

    private static final String URL =
            "jdbc:oracle:thin:@localhost:1521:XE";
    private static final String USER = "fms_user";
    private static final String PASSWORD = "fms123";

    public static Connection getConnection() {
        Connection conn = null;

        try {
            conn = DriverManager.getConnection(URL, USER, PASSWORD);
            System.out.println("Database connected successfully");
        } catch (Exception e) {
            System.out.println("Database connection failed");
            e.printStackTrace();
        }

        return conn;
    }
}

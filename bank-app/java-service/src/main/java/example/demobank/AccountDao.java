package example.demobank;

import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.SQLException;
import java.sql.Statement;

public class AccountDao {

    private final Connection connection;

    public AccountDao(Connection connection) {
        this.connection = connection;
    }

    public ResultSet findByIban(String iban) throws SQLException {
        Statement statement = connection.createStatement();
        return statement.executeQuery("SELECT * FROM accounts WHERE iban = '" + iban + "'");
    }

    public ResultSet findById(long id) throws SQLException {
        PreparedStatement statement = connection.prepareStatement("SELECT * FROM accounts WHERE id = ?");
        statement.setLong(1, id);
        return statement.executeQuery();
    }
}

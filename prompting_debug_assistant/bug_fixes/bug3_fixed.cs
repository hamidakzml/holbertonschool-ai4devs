using System;

class Program
{
    static void Main()
    {
        string username = null;

        Console.WriteLine("Welcome!");

        if (!string.IsNullOrEmpty(username))
        {
            Console.WriteLine("Hello " + username);
        }
        else
        {
            Console.WriteLine("No username provided.");
        }
    }
}

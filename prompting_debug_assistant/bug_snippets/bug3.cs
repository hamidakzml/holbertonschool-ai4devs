using System;

class Program
{
    static void Main()
    {
        string username = null;

        Console.WriteLine("Welcome!");

        if (username.Length > 0)
        {
            Console.WriteLine("Hello " + username);
        }
        else
        {
            Console.WriteLine("No username provided.");
        }
    }
}






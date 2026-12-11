(
    select
        Users.name as results
    from Users
    join MovieRating on MovieRating.user_id = Users.user_id
    group by Users.user_id
    order by count(*) desc, name
    limit 1
)
union all
(
    select
        Movies.title as results
    from Movies
    join MovieRating on MovieRating.movie_id = Movies.movie_id
    where MovieRating.created_at >= '2020-02-01' and MovieRating.created_at <= '2020-02-29'
    group by Movies.movie_id
    order by avg(MovieRating.rating) desc, title
    limit 1
)
## parse benchmark: dq-crlf-readme

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-dq-crlf-readme-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-dq-crlf-readme-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: dq-crlf-readme

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-dq-crlf-readme-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-dq-crlf-readme-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-dq-crlf-readme: MB/s](./ryml-bm-parse-dq-crlf-readme-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-dq-crlf-readme-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-dq-crlf-readme: CPU time](./ryml-bm-parse-dq-crlf-readme-cmp-cpu_time_ms.png)](./ryml-bm-parse-dq-crlf-readme-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                                parse benchmark: dq-crlf-readme                                 |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  232.02 |   9.35x |  835.26% |          0.67 |       0.11x |     -89.31% |
| ryml.ievt_noresize  |  222.47 |   8.97x |  796.73% |          0.70 |       0.11x |     -88.85% |
| ryml.tree           |  239.53 |   9.66x |  865.51% |          0.65 |       0.10x |     -89.64% |
| libyaml_arena       |  145.78 |   5.88x |  487.62% |          1.07 |       0.17x |     -82.98% |
| libyaml_arena_reuse |  146.21 |   5.89x |  489.37% |          1.06 |       0.17x |     -83.03% |
| libfyaml_arena      |  169.56 |   6.83x |  583.47% |          0.92 |       0.15x |     -85.37% |
| yamlcpp_arena       |   24.81 |   1.00x |    0.00% |          6.26 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```


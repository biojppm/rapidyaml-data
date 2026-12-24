## emit benchmark: scalar_plain_multiline

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-scalar_plain_multiline-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-scalar_plain_multiline-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: scalar_plain_multiline

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-scalar_plain_multiline-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-scalar_plain_multiline-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-scalar_plain_multiline: MB/s](./ryml-bm-emit-scalar_plain_multiline-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-scalar_plain_multiline-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-scalar_plain_multiline: CPU time](./ryml-bm-emit-scalar_plain_multiline-cmp-cpu_time_ms.png)](./ryml-bm-emit-scalar_plain_multiline-cmp-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------+
|                             emit benchmark: scalar_plain_multiline                            |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml.ievt         | 1922.94 | 215.39x | 21438.98% |          0.04 |       0.00x |     -99.54% |
| ryml.tree         | 2608.90 | 292.22x | 29122.46% |          0.03 |       0.00x |     -99.66% |
| fyaml_str_reserve |   52.98 |   5.93x |   493.42% |          1.36 |       0.17x |     -83.15% |
| fyaml_str         |   52.83 |   5.92x |   491.73% |          1.36 |       0.17x |     -83.10% |
| fyaml_ostream     |   52.75 |   5.91x |   490.87% |          1.37 |       0.17x |     -83.08% |
| yamlcpp_          |    8.93 |   1.00x |     0.00% |          8.07 |       1.00x |       0.00% |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
```


## emit benchmark: typeIDs

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-typeIDs-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-typeIDs-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: typeIDs

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-typeIDs-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-typeIDs-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-typeIDs: MB/s](./ryml-bm-emit-typeIDs-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-typeIDs-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-typeIDs: CPU time](./ryml-bm-emit-typeIDs-cmp-cpu_time_ms.png)](./ryml-bm-emit-typeIDs-cmp-cpu_time_ms.png)

```
+----------------------------------------------------------------------------------------------+
|                                   emit benchmark: typeIDs                                    |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt         | 1118.90 |  99.39x | 9839.19% |         70.92 |       0.01x |     -98.99% |
| ryml.tree         | 1127.52 | 100.16x | 9915.77% |         70.38 |       0.01x |     -99.00% |
| fyaml_str_reserve |   23.51 |   2.09x |  108.83% |       3375.53 |       0.48x |     -52.12% |
| fyaml_str         |   23.76 |   2.11x |  111.09% |       3339.50 |       0.47x |     -52.63% |
| fyaml_ostream     |   23.26 |   2.07x |  106.59% |       3412.20 |       0.48x |     -51.59% |
| yamlcpp_          |   11.26 |   1.00x |    0.00% |       7049.27 |       1.00x |       0.00% |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
```

